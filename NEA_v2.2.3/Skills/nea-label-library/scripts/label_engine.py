#!/usr/bin/env python3
"""NEA Label Builder Deterministic OpenXML Engine (NEA-SCR-005)
Version: 2.3.0
Pure Python standard-library engine (zero external dependencies) for:
  1. Discovering canonical label templates, region profiles, and label-maker exporters.
  2. Formatting structured cabling labels using expandable region_profiles.json
     (default: St. Louis STL standard BLDG-LEVELPOST-PANELPORT[SUFFIX], plus ANSI/TIA-606-D).
  3. Extracting label lists directly from attached NEA Cable_Running_List.xlsx workbooks.
  4. Populating canonical or custom-uploaded Excel label templates with bit-for-bit
     print-geometry preservation (margins, paperSize=1, scale=100%, cols, row_hts,
     mergeCells, textRotation) and geometry-locked Page 1..N tab cloning on overflow.
  5. Exporting flat-table CSV/XLSX files for Brady Workstation / Panduit Easy-Mark Plus.
  6. Auditing new templates (--audit-template), verifying zero-drift geometry parity
     (--verify-geometry), running region test vectors (--test-regions), and emitting
     cryptographic NEA-WRT-<12hex> write receipts.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape as xml_escape

VERSION = "2.3.0"

NS_MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
NS_MC = "http://schemas.openxmlformats.org/markup-compatibility/2006"
NS_X14AC = "http://schemas.microsoft.com/office/spreadsheetml/2009/9/ac"
NS_XR = "http://schemas.microsoft.com/office/spreadsheetml/2014/revision"
NS_XR2 = "http://schemas.microsoft.com/office/spreadsheetml/2015/revision2"
NS_XR3 = "http://schemas.microsoft.com/office/spreadsheetml/2016/revision3"

ET.register_namespace("", NS_MAIN)
ET.register_namespace("r", NS_REL)
ET.register_namespace("mc", NS_MC)
ET.register_namespace("x14ac", NS_X14AC)
ET.register_namespace("xr", NS_XR)
ET.register_namespace("xr2", NS_XR2)
ET.register_namespace("xr3", NS_XR3)

WORKSHEET_OPEN_TAG = (
    '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
    'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
    'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
    'mc:Ignorable="x14ac xr xr2 xr3" '
    'xmlns:x14ac="http://schemas.microsoft.com/office/spreadsheetml/2009/9/ac" '
    'xmlns:xr="http://schemas.microsoft.com/office/spreadsheetml/2014/revision" '
    'xmlns:xr2="http://schemas.microsoft.com/office/spreadsheetml/2015/revision2" '
    'xmlns:xr3="http://schemas.microsoft.com/office/spreadsheetml/2016/revision3">'
)


def locate_library_dir() -> str:
    """Finds templates/ (inside Skill zip) or Templates/Labels/ (in master repo)."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "..", "templates"),
        os.path.join(here, "..", "Templates", "Labels"),
        os.path.join(os.getcwd(), "templates"),
        os.path.join(os.getcwd(), "Templates", "Labels"),
    ]
    for c in candidates:
        p = os.path.abspath(c)
        if os.path.isfile(os.path.join(p, "label_catalog.json")):
            return p
    raise FileNotFoundError(
        "[EXTRACTION BLOCKED — LIBRARY NOT FOUND]: Could not locate label_catalog.json in templates/ or Templates/Labels/"
    )


def load_registries(lib_dir: str):
    with open(os.path.join(lib_dir, "label_catalog.json"), "r", encoding="utf-8") as f:
        catalog = json.load(f)
    with open(os.path.join(lib_dir, "region_profiles.json"), "r", encoding="utf-8") as f:
        regions = json.load(f)
    with open(os.path.join(lib_dir, "exporter_profiles.json"), "r", encoding="utf-8") as f:
        exporters = json.load(f)
    return catalog, regions, exporters


def col_to_idx(col_str: str) -> int:
    n = 0
    for ch in col_str.upper():
        n = n * 26 + (ord(ch) - 64)
    return n


def split_ref(ref: str):
    m = re.match(r"^([A-Za-z]+)([0-9]+)$", ref)
    if not m:
        raise ValueError(f"Invalid cell ref: {ref}")
    return m.group(1).upper(), int(m.group(2))


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_sheet_geometry(sxml: ET.Element):
    ns = {"m": NS_MAIN}
    cols = [
        (c.attrib.get("min"), c.attrib.get("max"), c.attrib.get("width"), c.attrib.get("customWidth"))
        for c in sxml.findall("m:cols/m:col", ns)
    ]
    rows = [
        (int(r.attrib["r"]), r.attrib.get("ht"), r.attrib.get("customHeight"))
        for r in sxml.findall("m:sheetData/m:row", ns)
        if r.attrib.get("ht")
    ]
    merges = sorted([m.attrib["ref"] for m in sxml.findall("m:mergeCells/m:mergeCell", ns)])
    pm = sxml.find("m:pageMargins", ns)
    margins = dict(pm.attrib) if pm is not None else {}
    ps = sxml.find("m:pageSetup", ns)
    ori = ps.attrib.get("orientation", "portrait") if ps is not None else "portrait"
    sfp = sxml.find("m:sheetFormatPr", ns)
    def_ht = sfp.attrib.get("defaultRowHeight", "15") if sfp is not None else "15"
    obj = {
        "cols": cols,
        "rows": rows,
        "merges": merges,
        "margins": margins,
        "orientation": ori,
        "defaultRowHeight": def_ht,
    }
    sig = hashlib.sha256(json.dumps(obj, sort_keys=True).encode("utf-8")).hexdigest()[:12]
    return obj, sig


def normalize_worksheet_xml(root: ET.Element) -> bytes:
    ns = {"m": NS_MAIN}
    # Sort rows and cells strictly ascending (ECMA-376 Desktop Excel requirement)
    sd = root.find("m:sheetData", ns)
    if sd is not None:
        rows = list(sd.findall("m:row", ns))
        rows.sort(key=lambda r: int(r.attrib.get("r", "0")))
        for r in rows:
            cells = list(r.findall("m:c", ns))
            cells.sort(key=lambda c: col_to_idx(split_ref(c.attrib["r"])[0]))
            for c in list(r):
                r.remove(c)
            for c in cells:
                r.append(c)
        for r in list(sd):
            sd.remove(r)
        for r in rows:
            sd.append(r)
    raw = ET.tostring(root, encoding="unicode")
    raw = re.sub(r"<worksheet\b[^>]*>", WORKSHEET_OPEN_TAG, raw, count=1)
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n' + raw).encode("utf-8")


def validate_xlsx_integrity(xlsx_path: str) -> list:
    issues = []
    with zipfile.ZipFile(xlsx_path, "r") as zf:
        names = set(zf.namelist())
        for req in ("[Content_Types].xml", "_rels/.rels", "xl/workbook.xml", "xl/_rels/workbook.xml.rels", "xl/styles.xml"):
            if req not in names:
                issues.append(f"Missing required OpenXML part: {req}")
        for fn in sorted(names):
            if fn.endswith(".xml") or fn.endswith(".rels"):
                data = zf.read(fn)
                try:
                    ET.fromstring(data)
                except ET.ParseError as e:
                    issues.append(f"XML parse error in {fn}: {e}")
                if b"ns0:" in data or b"ns1:" in data:
                    issues.append(f"Unregistered ns0/ns1 prefix pollution in {fn}")
        # Verify sheetData ascending order & print scale=100
        ns = {"m": NS_MAIN}
        for fn in sorted(names):
            if fn.startswith("xl/worksheets/sheet") and fn.endswith(".xml"):
                sxml = ET.fromstring(zf.read(fn))
                prev_r = 0
                for row in sxml.findall("m:sheetData/m:row", ns):
                    rn = int(row.attrib["r"])
                    if rn <= prev_r:
                        issues.append(f"Non-ascending row {rn} in {fn}")
                    prev_r = rn
                    prev_c = 0
                    for c in row.findall("m:c", ns):
                        ci = col_to_idx(split_ref(c.attrib["r"])[0])
                        if ci <= prev_c:
                            issues.append(f"Non-ascending cell {c.attrib['r']} in {fn}")
                        prev_c = ci
                ps = sxml.find("m:pageSetup", ns)
                if ps is not None and ps.attrib.get("fitToWidth") and ps.attrib.get("scale") != "100":
                    issues.append(f"fitToPage scaling detected in {fn} (forbidden for sticky-back labels)")
    return issues


def format_region_label(profile: dict, spec: dict) -> str:
    """Formats a single label using a region_profiles.json profile."""
    if spec.get("verbatim"):
        return str(spec["verbatim"])
    delim = spec.get("delim", spec.get("delimiter", profile.get("delimiter", "-")))
    allowed_delims = profile.get("allowed_delimiters", [delim])
    if delim not in allowed_delims:
        raise ValueError(f"Delimiter '{delim}' not allowed by region '{profile.get('market_name')}' (allowed: {allowed_delims})")

    panel = int(spec["panel"])
    port = int(spec["port"])
    pnum_cfg = profile.get("panel_numbering", {})
    mode = pnum_cfg.get("mode", "hundreds_per_panel")
    if mode == "hundreds_per_panel":
        panel_port = str(panel * 100 + port)
    elif mode == "zero_padded_port":
        panel_port = f"{panel:02d}:{port:02d}"
    else:
        panel_port = f"{panel}-{port:02d}"

    suffix = spec.get("suffix", profile.get("default_suffix", ""))
    end = spec.get("end", "jack").lower()
    fmt = profile["closet_format"] if end == "closet" else profile["jack_format"]
    return fmt.format(
        building=str(spec.get("building", "")),
        level_post=str(spec.get("level_post", "")),
        delim=delim,
        panel=panel,
        port=port,
        panel_port=panel_port,
        suffix=suffix,
    )


def expand_manifest_labels(manifest: dict, regions: dict) -> list:
    """Expands manifest labels, range_blocks, or crl_source into normalized item dicts."""
    default_region_id = manifest.get("region", regions.get("default_region", "STL"))
    items = []

    for raw in manifest.get("labels", []):
        if isinstance(raw, str):
            items.append({"text": raw, "lines": [raw], "color": ""})
        elif isinstance(raw, dict):
            if "lines" in raw:
                lines = [str(x) for x in raw["lines"]]
                items.append({"text": " / ".join(lines), "lines": lines, "color": str(raw.get("color", "")), "near_end": raw.get("near_end", ""), "far_end": raw.get("far_end", ""), "cable_type": raw.get("cable_type", "")})
            else:
                txt = str(raw.get("text", raw.get("id", "")))
                items.append({"text": txt, "lines": [txt], "color": str(raw.get("color", "")), "near_end": raw.get("near_end", ""), "far_end": raw.get("far_end", ""), "cable_type": raw.get("cable_type", "")})

    for rb in manifest.get("range_blocks", []):
        rid = rb.get("region", default_region_id)
        if rid not in regions["profiles"]:
            raise ValueError(f"Unknown region profile: {rid}")
        prof = regions["profiles"][rid]
        p_start = int(rb["port_start"])
        p_end = int(rb["port_end"])
        repeat = int(rb.get("repeat_each", 1))
        for port in range(p_start, p_end + 1):
            spec = dict(rb)
            spec["port"] = port
            txt = format_region_label(prof, spec)
            for _ in range(repeat):
                items.append({"text": txt, "lines": [txt], "color": str(rb.get("color", ""))})

    if manifest.get("crl_source"):
        crl_items = extract_labels_from_crl(
            manifest["crl_source"],
            end=manifest.get("crl_end", "both"),
            prefix_override=manifest.get("crl_prefix", ""),
        )
        items.extend(crl_items)

    return items


def extract_labels_from_crl(crl_path: str, end: str = "both", prefix_override: str = "") -> list:
    """Pure-stdlib OpenXML extractor for NEA Cable_Running_List.xlsx."""
    ns = {"m": NS_MAIN}
    with zipfile.ZipFile(crl_path, "r") as zf:
        wb = ET.fromstring(zf.read("xl/workbook.xml"))
        sheets = [s.attrib["name"] for s in wb.findall(".//m:sheets/m:sheet", ns)]
        target_idx = next((i for i, n in enumerate(sheets) if "cable running list" in n.lower()), 0)
        sxml = ET.fromstring(zf.read(f"xl/worksheets/sheet{target_idx+1}.xml"))
        sst = []
        if "xl/sharedStrings.xml" in zf.namelist():
            for si in ET.fromstring(zf.read("xl/sharedStrings.xml")).findall(".//m:si", ns):
                sst.append("".join(t.text or "" for t in si.findall(".//m:t", ns)))

    def cell_val(c):
        v = c.find("m:v", ns)
        if v is None or v.text is None:
            return ""
        if c.attrib.get("t") == "s":
            return sst[int(v.text)].strip()
        return v.text.strip()

    items = []
    for row in sxml.findall("m:sheetData/m:row", ns):
        rnum = int(row.attrib["r"])
        if rnum < 3:
            continue
        vals = {}
        for c in row.findall("m:c", ns):
            col, _ = split_ref(c.attrib["r"])
            vals[col] = cell_val(c)
        run_id = vals.get("A", "")
        if not run_id:
            continue
        ne = "-".join(x for x in [vals.get("C", ""), vals.get("D", ""), vals.get("E", "")] if x)
        fe = "-".join(x for x in [vals.get("G", ""), vals.get("H", ""), vals.get("I", "")] if x)
        cable_type = vals.get("L", "") or vals.get("K", "")
        if end in ("fe", "jack"):
            txt = f"{prefix_override}{fe}" if fe else run_id
            items.append({"text": txt, "lines": [txt], "near_end": ne, "far_end": fe, "cable_type": cable_type, "color": ""})
        elif end in ("ne", "closet"):
            txt = f"{prefix_override}{ne}" if ne else run_id
            items.append({"text": txt, "lines": [txt], "near_end": ne, "far_end": fe, "cable_type": cable_type, "color": ""})
        else:
            # 'both': emit FE (jack) and NE (closet)
            if fe:
                items.append({"text": f"{prefix_override}{fe}", "lines": [f"{prefix_override}{fe}"], "near_end": ne, "far_end": fe, "cable_type": cable_type, "color": ""})
            if ne:
                items.append({"text": f"{prefix_override}{ne}", "lines": [f"{prefix_override}{ne}"], "near_end": ne, "far_end": fe, "cable_type": cable_type, "color": ""})
    return items


def populate_workbook(template_path: str, slot_defs: list, items: list, out_path: str, max_chars: int = 24):
    """Populates a canonical or custom .xlsx template with exact geometry preservation and Page 1..N cloning."""
    ns = {"m": NS_MAIN}
    slots_per_page = len(slot_defs)
    if slots_per_page == 0:
        raise ValueError("Template has 0 defined slots")
    total_pages = max(1, math.ceil(len(items) / slots_per_page))

    sst_list = []
    sst_idx = {}

    def intern_str(val: str) -> str:
        if val not in sst_idx:
            sst_idx[val] = len(sst_list)
            sst_list.append(val)
        return str(sst_idx[val])

    overflow_warnings = []

    with zipfile.ZipFile(template_path, "r") as zin:
        base_sheet_bytes = zin.read("xl/worksheets/sheet1.xml")
        orig_geom, orig_sig = extract_sheet_geometry(ET.fromstring(base_sheet_bytes))
        styles_bytes = zin.read("xl/styles.xml")
        has_theme = "xl/theme/theme1.xml" in zin.namelist()
        theme_bytes = zin.read("xl/theme/theme1.xml") if has_theme else None

    sheet_xmls = []
    for p_idx in range(total_pages):
        sxml = ET.fromstring(base_sheet_bytes)
        sv = sxml.find("m:sheetViews/m:sheetView", ns)
        if sv is not None:
            if p_idx == 0:
                sv.attrib["tabSelected"] = "1"
            else:
                sv.attrib.pop("tabSelected", None)

        # Index existing rows and cells so we preserve every cell's exact style (s=...)
        sd = sxml.find("m:sheetData", ns)
        row_map = {}
        cell_map = {}
        for row in sd.findall("m:row", ns):
            rn = int(row.attrib["r"])
            row_map[rn] = row
            for c in row.findall("m:c", ns):
                cell_map[c.attrib["r"]] = c

        def set_cell_str(ref: str, text: str):
            col, rn = split_ref(ref)
            if ref in cell_map:
                c = cell_map[ref]
            else:
                if rn not in row_map:
                    row_el = ET.SubElement(sd, f"{{{NS_MAIN}}}row", {"r": str(rn)})
                    row_map[rn] = row_el
                c = ET.SubElement(row_map[rn], f"{{{NS_MAIN}}}c", {"r": ref})
                cell_map[ref] = c
            for ch in list(c):
                c.remove(ch)
            c.attrib["t"] = "s"
            v = ET.SubElement(c, f"{{{NS_MAIN}}}v")
            v.text = intern_str(text)

        page_items = items[p_idx * slots_per_page : (p_idx + 1) * slots_per_page]
        for s_idx, item in enumerate(page_items):
            sdef = slot_defs[s_idx]
            cells = sdef["cells"]
            lines = item.get("lines") or [item.get("text", "")]
            mode = sdef.get("mode", "standard")
            # Fixed flanking labels (e.g., A / B on 4-port deskbox) written ONLY for populated slots
            for fref, fval in sdef.get("fixed", {}).items():
                set_cell_str(fref, fval)

            if len(cells) == 1:
                val = lines[0] if lines else ""
                if len(val) > max_chars:
                    overflow_warnings.append(f"RR-LBL-001: Page {p_idx+1} {cells[0]} '{val}' ({len(val)} chars > {max_chars} max)")
                set_cell_str(cells[0], val)
            elif mode in ("pair_or_single", "triple_or_single") and len(lines) == 1:
                # Write same ID across paired/triple cells or first cell depending on lines count
                val = lines[0]
                if len(val) > max_chars:
                    overflow_warnings.append(f"RR-LBL-001: Page {p_idx+1} {cells[0]} '{val}' ({len(val)} chars > {max_chars} max)")
                for cref in cells:
                    set_cell_str(cref, val)
            else:
                for idx_c, cref in enumerate(cells):
                    if idx_c < len(lines):
                        val = lines[idx_c]
                        if len(val) > max_chars:
                            overflow_warnings.append(f"RR-LBL-001: Page {p_idx+1} {cref} '{val}' ({len(val)} chars > {max_chars} max)")
                        set_cell_str(cref, val)

        _, new_sig = extract_sheet_geometry(sxml)
        if new_sig != orig_sig:
            raise RuntimeError(f"[WRITE BLOCKED — GEOMETRY DRIFT DETECTED]: Page {p_idx+1} sig {new_sig} != {orig_sig}")
        sheet_xmls.append(normalize_worksheet_xml(sxml))

    # Build workbook.xml, rels, content_types, sharedStrings.xml
    sheets_tags = []
    wb_rels_tags = []
    ct_overrides = [
        '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>',
        '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>',
        '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>',
    ]
    for idx in range(1, total_pages + 1):
        sheets_tags.append(f'<sheet name="Page {idx}" sheetId="{idx}" r:id="rId{idx}"/>')
        wb_rels_tags.append(
            f'<Relationship Id="rId{idx}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{idx}.xml"/>'
        )
        ct_overrides.append(
            f'<Override PartName="/xl/worksheets/sheet{idx}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
        )
    rid_styles = total_pages + 1
    rid_sst = total_pages + 2
    wb_rels_tags.append(
        f'<Relationship Id="rId{rid_styles}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    )
    wb_rels_tags.append(
        f'<Relationship Id="rId{rid_sst}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/>'
    )
    if has_theme:
        rid_theme = total_pages + 3
        wb_rels_tags.append(
            f'<Relationship Id="rId{rid_theme}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>'
        )
        ct_overrides.append(
            '<Override PartName="/xl/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
        )

    wb_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
        '<bookViews><workbookView xWindow="0" yWindow="0" windowWidth="18000" windowHeight="11000"/></bookViews>'
        f'<sheets>{"".join(sheets_tags)}</sheets>'
        '<calcPr calcId="191029"/>'
        '</workbook>'
    ).encode("utf-8")

    wb_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + "".join(wb_rels_tags)
        + '</Relationships>'
    ).encode("utf-8")

    root_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
        '</Relationships>'
    ).encode("utf-8")

    ct_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
        '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
        '<Default Extension="xml" ContentType="application/xml"/>'
        + "".join(ct_overrides)
        + '</Types>'
    ).encode("utf-8")

    si_parts = [f'<si><t xml:space="preserve">{xml_escape(s)}</t></si>' for s in sst_list]
    sst_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
        f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="{len(sst_list)}" uniqueCount="{len(sst_list)}">'
        + "".join(si_parts)
        + '</sst>'
    ).encode("utf-8")

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
        zout.writestr("[Content_Types].xml", ct_xml)
        zout.writestr("_rels/.rels", root_rels_xml)
        zout.writestr("xl/workbook.xml", wb_xml)
        zout.writestr("xl/_rels/workbook.xml.rels", wb_rels_xml)
        zout.writestr("xl/styles.xml", styles_bytes)
        if has_theme and theme_bytes:
            zout.writestr("xl/theme/theme1.xml", theme_bytes)
        zout.writestr("xl/sharedStrings.xml", sst_xml)
        for idx, sbytes in enumerate(sheet_xmls, start=1):
            zout.writestr(f"xl/worksheets/sheet{idx}.xml", sbytes)

    issues = validate_xlsx_integrity(out_path)
    if issues:
        raise RuntimeError(f"[WRITE BLOCKED — OPENXML INTEGRITY ERROR]: {issues}")

    out_sha = sha256_file(out_path)[:10]
    receipt = "NEA-WRT-" + hashlib.sha256(f"{out_sha}:{orig_sig}:{len(items)}:{total_pages}".encode()).hexdigest()[:12].upper()
    return {
        "out_path": out_path,
        "out_sha256": out_sha,
        "geometry_sha256": orig_sig,
        "labels_written": len(items),
        "pages": total_pages,
        "overflow_warnings": overflow_warnings,
        "receipt": receipt,
    }


def export_flat_labels(items: list, exporter_id: str, exporters: dict, out_path: str):
    """Exports flat-table CSV or zero-merge XLSX for Brady Workstation / Panduit Easy-Mark Plus."""
    if exporter_id not in exporters["exporters"]:
        raise ValueError(f"Unknown exporter profile: {exporter_id}")
    prof = exporters["exporters"][exporter_id]
    cols = prof["columns"]

    rows = []
    for idx, item in enumerate(items, start=1):
        lines = item.get("lines") or [item.get("text", "")]
        row_map = {
            "Slot": str(idx),
            "Label_ID": lines[0] if lines else "",
            "Label_Text": item.get("text", ""),
            "Line_1": lines[0] if len(lines) > 0 else "",
            "Line_2": lines[1] if len(lines) > 1 else "",
            "Line_3": lines[2] if len(lines) > 2 else "",
            "Near_End": item.get("near_end", ""),
            "Far_End": item.get("far_end", ""),
            "Cable_Type": item.get("cable_type", ""),
            "Color": item.get("color", ""),
            "Quantity": "1",
        }
        rows.append([row_map.get(c, "") for c in cols])

    if prof["format"] == "csv":
        enc = "utf-8-sig" if prof.get("utf8_bom", True) else "utf-8"
        with open(out_path, "w", encoding=enc, newline="") as f:
            w = csv.writer(f)
            w.writerow(cols)
            w.writerows(rows)
    else:
        # Flat zero-merge XLSX with string-typed cells (preserves leading zeros)
        sst_list = []
        sst_idx = {}

        def intern(val):
            if val not in sst_idx:
                sst_idx[val] = len(sst_list)
                sst_list.append(val)
            return str(sst_idx[val])

        def col_l(n):
            s = ""
            while n:
                n, r = divmod(n - 1, 26)
                s = chr(65 + r) + s
            return s

        all_rows = [cols] + rows
        row_xmls = []
        for r_i, rvals in enumerate(all_rows, start=1):
            c_xmls = [f'<c r="{col_l(c_i)}{r_i}" t="s"><v>{intern(str(v))}</v></c>' for c_i, v in enumerate(rvals, start=1)]
            row_xmls.append(f'<row r="{r_i}">{"".join(c_xmls)}</row>')

        ws_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            + WORKSHEET_OPEN_TAG
            + f'<dimension ref="A1:{col_l(len(cols))}{len(all_rows)}"/>'
            + '<sheetViews><sheetView tabSelected="1" workbookViewId="0"/></sheetViews>'
            + '<sheetFormatPr defaultRowHeight="15"/>'
            + f'<sheetData>{"".join(row_xmls)}</sheetData>'
            + '</worksheet>'
        ).encode("utf-8")
        styles_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
            '<fonts count="1"><font><sz val="11"/><name val="Calibri"/></font></fonts>'
            '<fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills>'
            '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
            '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
            '<cellXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/></cellXfs>'
            '</styleSheet>'
        ).encode("utf-8")
        sname = prof.get("sheet_name", "Label_Data")
        wb_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
            f'<sheets><sheet name="{xml_escape(sname)}" sheetId="1" r:id="rId1"/></sheets>'
            '</workbook>'
        ).encode("utf-8")
        wb_rels = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
            '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/>'
            '</Relationships>'
        ).encode("utf-8")
        root_rels = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/>'
            '</Relationships>'
        ).encode("utf-8")
        ct_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>'
            '<Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'
            '<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'
            '<Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>'
            '</Types>'
        ).encode("utf-8")
        si_parts = [f'<si><t xml:space="preserve">{xml_escape(s)}</t></si>' for s in sst_list]
        sst_xml = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\r\n'
            f'<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="{len(sst_list)}" uniqueCount="{len(sst_list)}">'
            + "".join(si_parts) + '</sst>'
        ).encode("utf-8")
        with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
            zout.writestr("[Content_Types].xml", ct_xml)
            zout.writestr("_rels/.rels", root_rels)
            zout.writestr("xl/workbook.xml", wb_xml)
            zout.writestr("xl/_rels/workbook.xml.rels", wb_rels)
            zout.writestr("xl/styles.xml", styles_xml)
            zout.writestr("xl/sharedStrings.xml", sst_xml)
            zout.writestr("xl/worksheets/sheet1.xml", ws_xml)

    out_sha = sha256_file(out_path)[:10]
    receipt = "NEA-WRT-" + hashlib.sha256(f"{out_sha}:{exporter_id}:{len(items)}".encode()).hexdigest()[:12].upper()
    return {"out_path": out_path, "out_sha256": out_sha, "exporter": exporter_id, "labels_exported": len(items), "receipt": receipt}


def main():
    ap = argparse.ArgumentParser(description=f"NEA Label Builder OpenXML Engine v{VERSION}")
    ap.add_argument("--list-templates", action="store_true", help="List all canonical templates in label_catalog.json")
    ap.add_argument("--list-regions", action="store_true", help="List all regional profiles in region_profiles.json")
    ap.add_argument("--list-exporters", action="store_true", help="List all dedicated label-maker export profiles")
    ap.add_argument("--test-regions", action="store_true", help="Run all golden test vectors in region_profiles.json")
    ap.add_argument("--audit-template", metavar="XLSX", help="Forensic geometry audit of an .xlsx template")
    ap.add_argument("--verify-geometry", nargs=2, metavar=("ORIG_XLSX", "EDITED_XLSX"), help="Verify bit-for-bit print geometry parity")
    ap.add_argument("--extract-crl", metavar="CRL_XLSX", help="Extract label list JSON from an NEA Cable_Running_List.xlsx")
    ap.add_argument("--crl-end", default="both", choices=["jack", "closet", "both"], help="Endpoint extraction mode for --extract-crl")
    ap.add_argument("--generate", action="store_true", help="Populate a label workbook from --manifest JSON")
    ap.add_argument("--manifest", metavar="JSON", help="Path to labels manifest JSON")
    ap.add_argument("--export", metavar="EXPORTER_ID", help="Export flat CSV/XLSX using exporter_profiles.json")
    ap.add_argument("--out", metavar="OUT_PATH", help="Output file path")
    args = ap.parse_args()

    if args.audit_template:
        with zipfile.ZipFile(args.audit_template, "r") as zf:
            sxml = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        geom, sig = extract_sheet_geometry(sxml)
        issues = validate_xlsx_integrity(args.audit_template)
        print(json.dumps({"file": args.audit_template, "geometry_sha256": sig, "integrity_issues": issues, "geometry": geom}, indent=2))
        sys.exit(0 if not issues else 1)

    if args.verify_geometry:
        orig_p, edit_p = args.verify_geometry
        with zipfile.ZipFile(orig_p, "r") as z1:
            _, sig1 = extract_sheet_geometry(ET.fromstring(z1.read("xl/worksheets/sheet1.xml")))
        issues = validate_xlsx_integrity(edit_p)
        with zipfile.ZipFile(edit_p, "r") as z2:
            sheets = sorted([n for n in z2.namelist() if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")])
            sigs = [extract_sheet_geometry(ET.fromstring(z2.read(sf)))[1] for sf in sheets]
        match = all(s == sig1 for s in sigs) and not issues
        status = "PASS" if match else "FAIL"
        rcpt = "NEA-VRF-" + hashlib.sha256(f"{sig1}:{sigs}:{status}".encode()).hexdigest()[:12].upper()
        print(f"[GEOMETRY-VERIFIED: {status} | {rcpt}] orig={sig1} sheets={sigs} openxml_issues={len(issues)}")
        if issues:
            for iss in issues:
                print(f"  - {iss}")
        sys.exit(0 if match else 1)

    lib_dir = locate_library_dir()
    catalog, regions, exporters = load_registries(lib_dir)

    if args.list_templates:
        print(f"=== NEA Label Catalog (v{VERSION} | {len(catalog['templates'])} Canonical Templates) ===")
        for tid, info in catalog["templates"].items():
            print(f"  {tid:<28} | {info['family']:<20} | {info['slots_per_page']:>3}/pg | max_ch={info['max_chars_per_slot']:>2} | geom={info['geometry_sha256']} | {info['description']}")
        return

    if args.list_regions:
        print(f"=== NEA Region Profiles (Default: {regions['default_region']}) ===")
        for rid, prof in regions["profiles"].items():
            print(f"  {rid:<12} | {prof['market_name']} | jack={prof['jack_format']} | closet={prof['closet_format']}")
        return

    if args.list_exporters:
        print("=== NEA Label-Maker Exporters ===")
        for eid, prof in exporters["exporters"].items():
            print(f"  {eid:<24} | {prof['format'].upper():<4} | {prof['name']} | cols={prof['columns']}")
        return

    if args.test_regions:
        passed = 0
        failed = 0
        for rid, prof in regions["profiles"].items():
            for tv in prof.get("test_vectors", []):
                got = format_region_label(prof, tv["input"])
                ok = got == tv["expected"]
                if ok:
                    passed += 1
                    print(f"  [PASS] {rid} :: {tv['name']} -> {got}")
                else:
                    failed += 1
                    print(f"  [FAIL] {rid} :: {tv['name']} -> got '{got}', expected '{tv['expected']}'")
        print(f"Region Profile Tests: {passed} passed, {failed} failed")
        sys.exit(0 if failed == 0 else 1)

    if args.extract_crl:
        items = extract_labels_from_crl(args.extract_crl, end=args.crl_end)
        print(json.dumps({"crl_source": args.extract_crl, "count": len(items), "labels": items}, indent=2))
        return

    if args.generate:
        if not args.manifest or not args.out:
            raise SystemExit("ERROR: --generate requires --manifest <json> and --out <path>")
        with open(args.manifest, "r", encoding="utf-8") as f:
            manifest = json.load(f)
        items = expand_manifest_labels(manifest, regions)
        if not items:
            raise SystemExit("[WRITE BLOCKED — EMPTY LABEL LIST]: Manifest produced 0 labels.")

        if args.export:
            res = export_flat_labels(items, args.export, exporters, args.out)
            print(f"[WRITE-VERIFIED: PASS | {res['receipt']}] Exporter={res['exporter']} | Labels={res['labels_exported']} | SHA256={res['out_sha256']} | Out={res['out_path']}")
            return

        custom_tpl = manifest.get("custom_template_path")
        if custom_tpl:
            tpl_path = custom_tpl
            slot_defs = manifest.get("custom_slots")
            if not slot_defs:
                raise SystemExit("[WRITE BLOCKED]: custom_template_path requires custom_slots list in manifest.")
            max_ch = int(manifest.get("max_chars_per_slot", 24))
        else:
            tid = manifest.get("template_id")
            if tid not in catalog["templates"]:
                raise SystemExit(f"[WRITE BLOCKED — UNKNOWN TEMPLATE]: '{tid}' not in label_catalog.json")
            tinfo = catalog["templates"][tid]
            tpl_path = os.path.join(lib_dir, tinfo["file"])
            slot_defs = tinfo["slots"]
            max_ch = int(tinfo.get("max_chars_per_slot", 24))

        res = populate_workbook(tpl_path, slot_defs, items, args.out, max_chars=max_ch)
        print(
            f"[WRITE-VERIFIED: PASS | {res['receipt']}] Labels={res['labels_written']} | "
            f"Pages={res['pages']} | GeomSHA={res['geometry_sha256']} | "
            f"SHA256={res['out_sha256']} | Warnings={len(res['overflow_warnings'])} | Out={res['out_path']}"
        )
        for w in res["overflow_warnings"][:20]:
            print(f"  [WARN] {w}")
        return

    ap.print_help()


if __name__ == "__main__":
    main()
