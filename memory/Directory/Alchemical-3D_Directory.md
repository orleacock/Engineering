---
title: "Alchemical-3D — Memory & Repository Directory Tree"
entity: "Alchemical-3D"
compartment: "cleanroom"
type: "entity-directory"
tree_hash: "0f4422b684df"
last_synced: "2026-12-03"
---

# 🗂️ `Alchemical-3D` — Directory Lookup Map (`entity: Alchemical-3D`)

> **Turn-1 Cold-Start Location Map (`pre-commit-gate` Stage X)**: Read this note on Turn 1 to resolve exact file paths across `<memory_root>/` and `Alchemical-3D` repositories without running `ls`, `find`, or `os.listdir` probes. Cross-entity repositories outside `Alchemical-3D` are strictly excluded (`CROSS_ENTITY_CONTAMINATION` firewall).

- **Directory Index**: [`Directory_Index.md`](Directory_Index.md) | **Task Umbrella**: [`Alchemical-3D_Tasks.md`](../Tasks/Alchemical-3D_Tasks.md)

---

## 1. `Alchemical-3D` Memory Dossiers, Standards & Templates (`<memory_root>/`)

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── Diagrams/
│   └── Project_Ecosystem_Map.canvas
├── Directory/
│   ├── Alchemical-3D_Decision_Router.md
│   ├── Alchemical-3D_Directory.md
│   ├── Alchemical-3D_memory_index.json
│   └── Directory_Index.md
├── Host_Runtime/
│   ├── Pages/
│   └── Host_Runtime_Lessons.md
├── Principles/
│   └── Engineering_Principles.md
├── Profile/
│   └── Decision_Profile.md
├── Projects/
│   ├── A3DP_Gantry_Assembly/
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── A3DP_Gantry_Assembly.md
│   │   ├── A3DP_Gantry_Assembly_Hardware.md
│   │   ├── A3DP_Gantry_Assembly_Lessons_Learned.md
│   │   └── A3DP_Gantry_Assembly_Playbooks.md
│   ├── Alchemical_Web_Docs/
│   │   ├── Archive/
│   │   │   └── Alchemical_Web_Docs_Lessons_Archive.md
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Alchemical_Web_Docs.md
│   │   ├── Alchemical_Web_Docs_Lessons_Learned.md
│   │   ├── Alchemical_Web_Docs_Playbooks.md
│   │   └── Alchemical_Web_Docs_Software.md
│   ├── Alembic_Toolhead/
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Alembic_Toolhead.md
│   │   ├── Alembic_Toolhead_Hardware.md
│   │   ├── Alembic_Toolhead_Lessons_Learned.md
│   │   └── Alembic_Toolhead_Playbooks.md
│   ├── Apprentice/
│   │   ├── Archive/
│   │   │   ├── Apprentice_Lessons_Archive.md
│   │   │   └── Apprentice_Lessons_Archive_Vol_02.md
│   │   ├── Pages/
│   │   │   ├── Apprentice_Lessons_Vol_02.md
│   │   │   ├── Apprentice_Lessons_Vol_03.md
│   │   │   └── Apprentice_Lessons_Vol_04.md
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Apprentice.md
│   │   ├── Apprentice_H5_Slim_Cold_Start_Handoff_Package.md
│   │   ├── Apprentice_Lessons_Learned.md
│   │   ├── Apprentice_Playbooks.md
│   │   └── Apprentice_Software.md
│   ├── Brand/
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Brand.md
│   │   ├── Brand_Lessons_Learned.md
│   │   ├── Brand_Playbooks.md
│   │   └── Brand_Software.md
│   ├── Extras/
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Extras.md
│   │   ├── Extras_Hardware.md
│   │   ├── Extras_Lessons_Learned.md
│   │   └── Extras_Playbooks.md
│   ├── Homunculus/
│   │   ├── Archive/
│   │   │   ├── Homunculus_Lessons_Archive.md
│   │   │   ├── Homunculus_Lessons_Archive_Vol_02.md
│   │   │   ├── Homunculus_Lessons_Archive_Vol_03.md
│   │   │   ├── Homunculus_Lessons_Archive_Vol_04.md
│   │   │   ├── Homunculus_Lessons_Archive_Vol_05.md
│   │   │   ├── Homunculus_Lessons_Archive_Vol_06.md
│   │   │   └── Homunculus_Lessons_Archive_Vol_07.md
│   │   ├── Pages/
│   │   │   └── Homunculus_Lessons_Vol_02.md
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Version_Logs/
│   │   │   ├── 2026-11-12_Claude_Sonnet_Memory_Retrieval_Weight_Balance_Audit_Rev3.md
│   │   │   ├── 2026-11-12_Gemini_Carbon_Security_and_Performance_Audit.md
│   │   │   ├── v0.1.0_to_v0.3.0_Foundation_and_Gateway_Worklog.md
│   │   │   ├── v0.3.1_Teach_Me_and_Turnkey_Worklog.md
│   │   │   ├── v0.3.2_Unified_Audit_and_Graduation_Worklog.md
│   │   │   ├── v0.3.3_Wave2_Performance_and_Pulse_Worklog.md
│   │   │   ├── v0.3.4_Wave3_OpenSSH_Seal_Signatures_Worklog.md
│   │   │   ├── v0.3.5_Efficiency_FastPath_and_Quarantine_Worklog.md
│   │   │   ├── v0.3.6_to_v0.3.7_Hydrogen_and_Memory_Hygiene_Worklog.md
│   │   │   ├── v0.3.8_Option_D_Plus_and_Apprentice_v2_6_1_Worklog.md
│   │   │   └── Version_Logs_and_Artifact_Registry.md
│   │   ├── Homunculus.md
│   │   ├── Homunculus_Cleanroom_Promotion_Diff.md
│   │   ├── Homunculus_Lessons_Learned.md
│   │   ├── Homunculus_Memory_Weight_and_Scoring_Reference.md
│   │   ├── Homunculus_Playbooks.md
│   │   ├── Homunculus_Script_Skill_Interaction_Matrix.md
│   │   ├── Homunculus_Software.md
│   │   ├── Homunculus_Stateful_Memory_Deployment_Plan.md
│   │   ├── Homunculus_Talking_Points.md
│   │   ├── Homunculus_Teach_Me_Sandbox_Dossier.md
│   │   └── Homunculus_Version_and_Benchmark_Ledger.md
│   ├── Maker-Tools/
│   │   ├── Archive/
│   │   │   └── Maker-Tools_Lessons_Archive.md
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Maker-Tools.md
│   │   ├── Maker-Tools_Lessons_Learned.md
│   │   ├── Maker-Tools_Playbooks.md
│   │   └── Maker-Tools_Software.md
│   ├── Organization_Profile/
│   │   ├── Archive/
│   │   │   └── Organization_Profile_Lessons_Archive.md
│   │   ├── Quarantine/
│   │   │   └── Quarantine_README.md
│   │   ├── Organization_Profile.md
│   │   ├── Organization_Profile_Lessons_Learned.md
│   │   ├── Organization_Profile_Playbooks.md
│   │   └── Organization_Profile_Software.md
│   ├── Pestle_Rotational_Bowden/
│   │   ├── Quarantine/
│   │   │   ├── 2026-11-14_Bionic_Pestle_Audit_Trial.md
│   │   │   └── Quarantine_README.md
│   │   ├── Pestle_Rotational_Bowden.md
│   │   ├── Pestle_Rotational_Bowden_Hardware.md
│   │   ├── Pestle_Rotational_Bowden_Lessons_Learned.md
│   │   └── Pestle_Rotational_Bowden_Playbooks.md
│   └── Pneuma_Remote_Air/
│       ├── Archive/
│       │   └── Pneuma_Remote_Air_Lessons_Archive.md
│       ├── Quarantine/
│       │   └── Quarantine_README.md
│       ├── Pneuma_Remote_Air.md
│       ├── Pneuma_Remote_Air_Hardware.md
│       ├── Pneuma_Remote_Air_Lessons_Learned.md
│       └── Pneuma_Remote_Air_Playbooks.md
├── Standards_and_Specs/
│   ├── Alchemical_Ecosystem_Links_and_Brand.md
│   ├── Alchemical_Style_and_Voice_Guide.md
│   ├── Author_Voice_and_Cadence.md
│   ├── Author_Voice_Cadence_Telemetry_Report.md
│   ├── Author_Voice_Verbatim_Exemplars.md
│   ├── Fasteners_and_Inserts.md
│   ├── Governance_and_Constraint_Architecture.md
│   ├── Image_and_Style_Rules.md
│   ├── Standards_Index.md
│   ├── Verifiable_Accuracy_and_Anti_Hallucination.md
│   └── Workspace_Gmail_MCP_Standard.md
├── Tasks/
│   └── Alchemical-3D_Tasks.md
├── Templates/
│   └── Color_Palettes/
│       ├── Alchemical3D_Color_Template.md
│       ├── Alchemical3D_Light_Color_Template.md
│       ├── Gruvbox_Local_Color_Template.md
│       └── NetCom_Corporate_Color_Template.md
├── AGENTS.md
└── README.md
+------------------------------------------------------------+
```

---

## 2. `Alchemical-3D` Repository Directory Trees (`11` Indexed)

### [`A3DP_Gantry_Assembly`](../Projects/A3DP_Gantry_Assembly/A3DP_Gantry_Assembly.md) (`hardware` | `HEAD: 2f33452de3c6` | `Tree: 26262283bb41`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/A3DP_Gantry_Assembly`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── Images/
│   └── formatted_assembly_images/
│       ├── LHS_R_Bearing.png
│       ├── LHS_R_Complete.png
│       ├── LHS_R_Exploded.png
│       ├── LHSF_Bearing.png
│       ├── LHSF_Complete.png
│       ├── LHSF_Exploded_Thin.png
│       ├── RHS_R_Bearing.png
│       ├── RHS_R_Complete.png
│       ├── RHS_R_Exploded.png
│       ├── RHSF_Bearing.png
│       ├── RHSF_Complete.png
│       ├── RHSF_Exploded_Thin.png
│       ├── RHSF_Tension.png
│       ├── XC_CM.png
│       ├── XC_TM.png
│       ├── XY_LHS_Bearing.png
│       ├── XY_LHS_F.png
│       ├── XY_LHS_R.png
│       ├── XY_RHS_Bearing.png
│       ├── XY_RHS_F.png
│       └── XY_RHS_R.png
├── .git/ (excluded)
├── Assembly_Guide.md
├── BOM.md
├── LICENSE
├── Print_Settings.md
├── README.md
└── Resources_and_Acknowledgements.md
+------------------------------------------------------------+
```

### [`Alchemical_Web_Docs`](../Projects/Alchemical_Web_Docs/Alchemical_Web_Docs.md) (`software` | `HEAD: 55b4795b1e8d` | `Tree: ca85ba29ef7a`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/alchemical-3d.github.io`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── .github/
│   └── workflows/
│       └── ci.yml
├── docs/
│   ├── assets/
│   │   └── images/
│   │       ├── img_core/
│   │       ├── img_pestle/
│   │       ├── img_retort/
│   │       ├── !Alchemical-3D-Badge-Gradient-PRIMARY.png
│   │       ├── !Alchemical-3D-Badge-Gradient-PRIMARY.svg
│   │       ├── alchemical-3d-icon.png
│   │       ├── Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.png
│   │       ├── alchemical_fire1_web.png
│   │       ├── Award.jpg
│   │       ├── Award.png
│   │       └── banner.png
│   ├── CNAME
│   ├── core.md
│   ├── index.md
│   ├── pestle.md
│   └── retort.md
├── .git/ (excluded)
├── .gitignore
├── mkdocs.yml
├── README.md
└── requirements.txt
+------------------------------------------------------------+
```

### [`Alembic_Toolhead`](../Projects/Alembic_Toolhead/Alembic_Toolhead.md) (`hardware` | `HEAD: c7eaca69624a` | `Tree: 78ce7aae3619`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Alembic_Toolhead`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── Images/
│   ├── formatted_assembly_images/
│   │   ├── bend_tool_combined.png
│   │   ├── chianflex_clamp_assembly.png
│   │   ├── fan_baffle.png
│   │   ├── fan_mount.png
│   │   ├── heatset_intake.png
│   │   ├── heatset_strain_relief.png
│   │   ├── main_body_grub.png
│   │   ├── mount.png
│   │   ├── o_ring.png
│   │   ├── optional_bdsensor_mount.png
│   │   ├── strain_relief.png
│   │   ├── tube_insertion.png
│   │   └── vertical_assembly.png
│   ├── full_images/
│   │   ├── alembic_angle_down.png
│   │   ├── alembic_angle_up.png
│   │   └── alembic_face.png
│   └── tool_images/
│       ├── tool_pipe_bend.png
│       └── tool_pipe_bend_5mm_space_example.png
├── STEP_Files/
│   ├── Alembic_Toolhead_V201 - 5mmODX3mmID_Alu_Tube.step
│   ├── Alembic_Toolhead_V201 - BD_Mod_Clamp.step
│   ├── Alembic_Toolhead_V201 - Belt_Clamp_9mm.step
│   ├── Alembic_Toolhead_V201 - Chainflex_Clamp_Base.step
│   ├── Alembic_Toolhead_V201 - Chainflex_Clamp_Main.step
│   ├── Alembic_Toolhead_V201 - Fan_Baffle_Takoto.step
│   ├── Alembic_Toolhead_V201 - Intake_6mmOD.step
│   ├── Alembic_Toolhead_V201 - Lower_Body.step
│   ├── Alembic_Toolhead_V201 - Manifold_Frame.step
│   ├── Alembic_Toolhead_V201 - NEMA14_.step
│   ├── Alembic_Toolhead_V201 - PC4-M10 Bowden Pass-Through.step
│   ├── Alembic_Toolhead_V201 - Pnuematic_Fitting_6mmOD.step
│   ├── Alembic_Toolhead_V201 - Pnuematic_Strain_Relief.step
│   ├── Alembic_Toolhead_V201 - Sensor_Retainer.step
│   ├── Alembic_Toolhead_V201 - Shim_06mm_BDsensor.step
│   ├── Bend_Tool_Lever.step
│   ├── Fan_Baffle_Dragon.step
│   ├── Part Studio 1 - Bend_Tool_Base.step
│   ├── Sensor_Retainer_Dragon-MZE.step
│   └── Shim_56_BDsensor_Dragon-MZE.step
├── STL_Files/
│   ├── BD_Mod_Clamp.stl
│   ├── Bend_Tool_Base.stl
│   ├── Bend_Tool_Lever.stl
│   ├── Chainflex_Clamp_Base.stl
│   ├── Chainflex_Clamp_Main.stl
│   ├── Fan_Baffle_Dragon.stl
│   ├── Fan_Baffle_Takoto.stl
│   ├── Intake_6mmOD.stl
│   ├── Lower_Body.stl
│   ├── Manifold_Frame.stl
│   ├── Pnuematic_Strain_Relief.stl
│   ├── Sensor_Retainer.stl
│   ├── Sensor_Retainer_Dragon-MZE.stl
│   ├── Shim_06mm_BDsensor.stl
│   └── Shim_56_BDsensor_Dragon-MZE.stl
├── .git/ (excluded)
├── ALPHA_&_DIRECTION.md
├── Assembly_Guide.md
├── BOM.md
├── LICENSE.md
├── Print_Settings.md
└── README.md
+------------------------------------------------------------+
```

### [`Apprentice`](../Projects/Apprentice/Apprentice.md) (`software` | `HEAD: 113b0b300ef6` | `Tree: b18c58046b8a`)
- **Repository Location**: `../../Alchemical3D/Apprentice`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── apprentice/
│   ├── tiers/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── tier_0gpu.py
│   │   ├── tier_l.py
│   │   ├── tier_m.py
│   │   └── tier_s.py
│   ├── __init__.py
│   ├── __main__.py
│   ├── backend_probes.py
│   ├── backends.py
│   ├── capabilities.py
│   ├── core.py
│   ├── draft_engine.py
│   ├── extractors.py
│   ├── gpu_probe.py
│   ├── grounding.py
│   ├── hook.py
│   ├── mcp_stdio.py
│   ├── planner.py
│   ├── read_pipeline.py
│   ├── review_critic.py
│   ├── safety.py
│   ├── sprint.py
│   └── validators.py
├── benchmarks/
│   ├── fixtures/
│   │   ├── code/
│   │   │   ├── backends.py
│   │   │   ├── capabilities.py
│   │   │   ├── grounding.py
│   │   │   ├── hook.py
│   │   │   ├── review_critic.py
│   │   │   └── safety.py
│   │   └── docs/
│   │       ├── assembly_guide.md
│   │       ├── hardware_bom.md
│   │       └── print_settings.md
│   ├── results/
│   │   ├── compare_20261130_190058_gemma-4-26b-a4b-it-ud_q4_k_xl_Q4_K_XL_aa3dcac_vs_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl/
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── compare_arc_b60_vulkan_f16_kv_49k_h5_slim_29b416c_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── compare_arc_b60_vulkan_f16_kv_49k_h5_slim_8566fb3_gemma4_ud_q4_k_xl_vs_arc_b60_vulkan_f16_kv_49k_gemma4_ud_q4_k_xl/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── compare_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── compare_exp_f16_kv_49k_gap1_rebalanced_gemma4_ud_iq3_s_vs_golden_v5_wave3b_gemma4_ud_iq3_s/
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── compare_post_d2d_rootfixes_gemma4_ud_iq3_s_vs_exp_f16_kv_49k_final_combined_f1d97f7_gemma4_ud_iq3_s/
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_452a086_run2_vs_run1/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_iq4nl_vs_golden_9070xt/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_iq4nl_vs_latest_9070xt/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_iq4nl_vs_qwen36_b60/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_q4kxl_vs_golden_9070xt/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_q4kxl_vs_iq4nl_b60/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_q4kxl_vs_latest_9070xt/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_gemma4_q4kxl_vs_qwen36_b60/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_qwen36_f16_vs_golden_9070xt/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   ├── h2h_arc_b60_qwen36_f16_vs_latest_9070xt/
│   │   │   ├── chart1_speed_wallclock_reasoning.png
│   │   │   ├── chart1_speed_wallclock_reasoning.svg
│   │   │   ├── chart2_efficiency_accuracy_comparison.png
│   │   │   ├── chart2_efficiency_accuracy_comparison.svg
│   │   │   ├── chart3_flat_relative_performance_scorecard.png
│   │   │   ├── chart3_flat_relative_performance_scorecard.svg
│   │   │   ├── comparison_summary.json
│   │   │   └── metrics_ledger.txt
│   │   └── ... (truncated at 160 entries)
+------------------------------------------------------------+
```

### [`Brand`](../Projects/Brand/Brand.md) (`software` | `HEAD: 49354b32094e` | `Tree: d0509ca37b2c`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Brand`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── assets/
│   ├── pdf/
│   │   ├── !Alchemical-3D-Badge-Gradient-PRIMARY.pdf
│   │   ├── !Alchemical-3D-Logo-Gradient-PRIMARY.pdf
│   │   ├── Alchemical--3D-Logo-BoW.pdf
│   │   ├── Alchemical-3D-Badge-BoW.pdf
│   │   ├── Alchemical-3D-Badge-Flat.pdf
│   │   ├── Alchemical-3D-Badge-Gradient-PRIMARY-Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.pdf
│   │   ├── Alchemical-3D-Badge-WoB.pdf
│   │   ├── Alchemical-3D-Logo-Flat.pdf
│   │   ├── Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.pdf
│   │   ├── Alchemical-3D-Logo-Gradient-Secondary-Transparent-Background_WL.pdf
│   │   └── Alchemical-3D-Logo-WoB.pdf
│   ├── png/
│   │   ├── !Alchemical-3D-Badge-Gradient-PRIMARY.png
│   │   ├── !Alchemical-3D-Logo-Gradient-PRIMARY.png
│   │   ├── Alchemical--3D-Logo-BoW.png
│   │   ├── Alchemical-3D-Badge-BoW.png
│   │   ├── Alchemical-3D-Badge-Flat.png
│   │   ├── Alchemical-3D-Badge-Gradient-PRIMARY-Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.png
│   │   ├── Alchemical-3D-Badge-WoB.png
│   │   ├── Alchemical-3D-Logo-Flat.png
│   │   ├── Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.png
│   │   ├── Alchemical-3D-Logo-Gradient-Secondary-Transparent-Background_WL.png
│   │   └── Alchemical-3D-Logo-WoB.png
│   └── svg/
│       ├── !Alchemical-3D-Badge-Gradient-PRIMARY.svg
│       ├── !Alchemical-3D-Logo-Gradient-PRIMARY.svg
│       ├── Alchemical--3D-Logo-BoW.svg
│       ├── Alchemical-3D-Badge-BoW.svg
│       ├── Alchemical-3D-Badge-Flat.svg
│       ├── Alchemical-3D-Badge-Gradient-PRIMARY-Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.svg
│       ├── Alchemical-3D-Badge-WoB.svg
│       ├── Alchemical-3D-Logo-Flat.svg
│       ├── Alchemical-3D-Logo-Gradient-PRIMARY-Transparent-Background.svg
│       ├── Alchemical-3D-Logo-Gradient-Secondary-Transparent-Background_WL.svg
│       └── Alchemical-3D-Logo-WoB.svg
├── images/
│   └── alchemical-cd-master-guideline.png
├── .git/ (excluded)
└── README.md
+------------------------------------------------------------+
```

### [`Extras`](../Projects/Extras/Extras.md) (`hardware` | `HEAD: cfef0fdbfcc8` | `Tree: 40edca68895b`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Extras`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── .git/ (excluded)
├── Alch_Cube_20mm_V4.stl
├── Alchemical_20mm_Cube.stl
└── README.md
+------------------------------------------------------------+
```

### [`Homunculus`](../Projects/Homunculus/Homunculus.md) (`software` | `HEAD: b78351274d2b` | `Tree: b6b8ac5ad1cf`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Homunculus`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── adapters/
│   ├── agents_md/
│   │   ├── AGENTS.md
│   │   └── README.md
│   ├── antigravity/
│   │   ├── hooks.json
│   │   └── README.md
│   ├── claude_code/
│   │   ├── CLAUDE.md
│   │   ├── README.md
│   │   └── settings.json
│   ├── claude_cowork/
│   │   └── README.md
│   └── cursor/
│       ├── rules/
│       │   ├── homunculus-co-engineering-partner.mdc
│       │   ├── homunculus-data-and-credential-safety.mdc
│       │   └── homunculus-verifiable-accuracy.mdc
│       └── README.md
├── addons/
│   ├── author-voice-cadence/
│   │   ├── corpus_inbox/
│   │   ├── scripts/
│   │   │   └── extract_voice_cadence.py
│   │   ├── templates/
│   │   │   ├── Cadence_Report_Template.md
│   │   │   └── Voice_Profile_Template.md
│   │   └── SKILL.md
│   └── hardware-cad-inspector/
│       ├── scripts/
│       │   └── inspect_hardware_ecosystem.py
│       └── SKILL.md
├── docs/
│   ├── Capabilities_and_Architecture_Guide.md
│   ├── Commands_and_Prompts_Reference.md
│   ├── Developer_Data_Safety_Guidelines.md
│   ├── FAQ.md
│   ├── Memory_Setup_README.md
│   ├── Quick_Start_and_Setup_Guide.md
│   └── Release_and_Community_Guide.md
├── hooks/
│   └── hooks.json
├── rules/
│   ├── co-engineering-partner.md
│   ├── data-and-credential-safety.md
│   └── verifiable-accuracy.md
├── scripts/
│   ├── audit_data_boundary.py
│   ├── audit_portability.py
│   ├── build_adapters.py
│   ├── homunculus_paths.py
│   ├── kernel_seal.json
│   ├── memory_gateway.py
│   └── script_contracts.json
├── skills/
│   ├── claim-verification/
│   │   ├── scripts/
│   │   │   └── verify_claims.py
│   │   └── SKILL.md
│   ├── doc-and-card-studio/
│   │   ├── references/
│   │   │   └── doc_templates.md
│   │   ├── scripts/
│   │   │   ├── audit_repo_docs.py
│   │   │   └── format_image.py
│   │   └── SKILL.md
│   ├── engineering-sandbox/
│   │   ├── references/
│   │   │   └── frame_playbooks.md
│   │   ├── scripts/
│   │   │   └── sandbox_runner.py
│   │   └── SKILL.md
│   ├── memory-hygiene/
│   │   ├── scripts/
│   │   │   └── audit_memory_hygiene.py
│   │   └── SKILL.md
│   ├── pre-commit-gate/
│   │   └── SKILL.md
│   ├── project-memory/
│   │   ├── scripts/
│   │   │   └── sync_memory.py
│   │   └── SKILL.md
│   ├── skill-architect/
│   │   ├── references/
│   │   │   ├── cleanup_and_builder_walkthroughs.md
│   │   │   └── ring0_sudo_protocol.md
│   │   ├── scripts/
│   │   │   └── audit_skill_hygiene.py
│   │   └── SKILL.md
│   ├── subagent-orchestrator/
│   │   ├── references/
│   │   │   ├── oracle_cli_cheatsheet.md
│   │   │   └── orchestration_playbooks.md
│   │   └── SKILL.md
│   ├── teach-me/
│   │   ├── references/
│   │   │   └── brief_authoring_playbook.md
│   │   ├── scripts/
│   │   │   └── teach_brief.py
│   │   └── SKILL.md
│   └── visual-studio/
│       ├── scripts/
│       │   └── render_diagram.py
│       └── SKILL.md
├── templates/
│   ├── community_sdk/
│   │   ├── addon_skeleton/
│   │   │   └── SKILL.md
│   │   ├── Addon_Memory_Integration_Playbook.md
│   │   └── README.md
│   ├── diagrams/
│   │   ├── Diagram_Blueprints/
│   │   │   ├── Benchmark_Progression_Dashboard_Blueprint.md
│   │   │   ├── Column_DataFlow_Blueprint.md
│   │   │   ├── Engineering_Comparison_Card_Blueprint.md
│   │   │   ├── Hardware_Pinout_and_Pneumatic_Blueprint.md
│   │   │   ├── Layered_Architecture_Blueprint.md
│   │   │   └── Spatial_Topology_Blueprint.md
│   │   └── Diagram_Palettes.json
│   ├── hooks/
│   │   ├── post-worktree-sync.sh
│   │   ├── pre-commit.sh
│   │   └── pre-push.sh
│   ├── ignore/
│   │   ├── .claudeignore
│   │   ├── .cursorignore
│   │   └── .geminiignore
│   ├── memory/
│   │   ├── AGENTS.md
│   │   ├── Decision_Profile.md
│   │   ├── Engineering_Principles.md
│   │   ├── Global_Standards_Index.md
│   │   ├── Memory_Map_README.md
│   │   ├── Project_Hardware.md
│   │   ├── Project_Hub.md
│   │   ├── Project_Lessons_Learned.md
│   │   ├── Project_Playbooks.md
│   │   ├── Project_Software.md
│   │   ├── Quarantine_Note.md
│   │   └── Task_Umbrella.md
│   └── homunculus_safety.example.json
├── tests/
│   ├── test_adapters.py
│   ├── test_claim_verification.py
│   ├── test_core_skills.py
│   ├── test_data_safety.py
│   ├── test_foundation.py
│   ├── test_project_memory.py
│   ├── test_teach_me.py
│   ├── test_v030_memory_platform.py
│   ├── test_v037_memory_hygiene.py
│   └── test_v038_option_d_plus.py
├── .git/ (excluded)
├── .gitignore
├── HOMUNCULUS_START_HERE.md
├── install.ps1
├── install.sh
├── LICENSE.md
└── README.md
+------------------------------------------------------------+
```

### [`Maker-Tools`](../Projects/Maker-Tools/Maker-Tools.md) (`software` | `HEAD: 29641c5802f8` | `Tree: 9c7d9625f4e2`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Maker-Tools`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── .git/ (excluded)
├── Filament_Guide.md
├── README.md
└── Tools_and_Hardware.md
+------------------------------------------------------------+
```

### [`Organization_Profile`](../Projects/Organization_Profile/Organization_Profile.md) (`software` | `HEAD: b74920e09eed` | `Tree: 2c1bd93b5b77`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/.github`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── profile/
│   └── README.md
└── .git/ (excluded)
+------------------------------------------------------------+
```

### [`Pestle_Rotational_Bowden`](../Projects/Pestle_Rotational_Bowden/Pestle_Rotational_Bowden.md) (`hardware` | `HEAD: 7197d2bed1fd` | `Tree: ac67baacbab6`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Pestle_Rotational_Bowden`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── images/
│   ├── Pestle1.png
│   ├── Pestle2.png
│   ├── Pestle3.png
│   ├── Pestle4.png
│   ├── Pestle_Title_Formatted.png
│   ├── PestleExploded1.png
│   ├── PestleExploded2.png
│   ├── PestleExploded3.png
│   ├── PestleExploded3_Formatted.png
│   ├── PestleExploded4.png
│   └── PestleExploded5.png
├── Releases/
│   └── 1.2/
│       ├── CAD/
│       │   └── Pestle_Rev-1.2.step
│       └── STLs/
│           ├── [a]_pestle_lever.stl
│           ├── [a]_pestle_rotation_brace.stl
│           ├── pestle_2020_extrusion_mount.stl
│           ├── pestle_3DFused_gantry_mount.stl
│           ├── pestle_main_body.stl
│           ├── pestle_motor_plate.stl
│           ├── pestle_top_plate.stl
│           └── README.md
├── .git/ (excluded)
├── .gitignore
├── LICENSE.md
└── README.md
+------------------------------------------------------------+
```

### [`Pneuma_Remote_Air`](../Projects/Pneuma_Remote_Air/Pneuma_Remote_Air.md) (`hardware` | `HEAD: 0702c9c1c541` | `Tree: c37739a571b2`)
- **Repository Location**: `/home/orin/Projects/Alchemical3D/Pneuma_Remote_Air`

```text
+------------------------------------------------------------+
            --- DIRECTORY STRUCTURE ---
+------------------------------------------------------------+

./
├── Firmware/
│   └── Pneuma_Control.cfg
├── Images/
│   ├── Assembly/
│   │   ├── Heatset_Back.png
│   │   ├── Heatset_Body.png
│   │   ├── Pneuma_Complete_Ext.png
│   │   ├── Pneuma_Complete_Table.png
│   │   ├── Pneuma_Explode.png
│   │   └── Pump_Mount.png
│   ├── Pneuma.png
│   ├── Pneuma_v2-4_back.png
│   └── Pneuma_v2-4_side.png
├── STEP_Files/
│   ├── Pneuma_201 - 1-8-NPT Direct_Action_Valve.step
│   ├── Pneuma_201 - Extrusion_Mount_A.step
│   ├── Pneuma_201 - Extrusion_Mount_B.step
│   ├── Pneuma_201 - Logo_Detail.step
│   ├── Pneuma_201 - Plug_Grommet_TPU.step
│   ├── Pneuma_201 - Pump_Mount.step
│   ├── Pneuma_201 - Table_Mount_TPU.step
│   ├── Pneuma_201 - TPU_Grommet.step
│   ├── Pneuma_201 - Vacuum_Pump.step
│   ├── Pneuma_201 parts - Front_Cover(1).step
│   ├── Pneuma_201 parts - Main_Body(1).step
│   └── Pneuma_201 parts - Rear_Cover(1).step
├── STL_Files/
│   ├── Pneuma_201 - Extrusion_Mount_A.stl
│   ├── Pneuma_201 - Extrusion_Mount_B.stl
│   ├── Pneuma_201 - Logo_Detail.stl
│   ├── Pneuma_201 - Plug_Grommet_TPU.stl
│   ├── Pneuma_201 - Pump_Mount.stl
│   ├── Pneuma_201 - Table_Mount_TPU.stl
│   ├── Pneuma_201 - TPU_Grommet.stl
│   ├── Pneuma_201 - Vacuum_Pump.stl
│   ├── Pneuma_201 parts - Front_Cover.stl
│   ├── Pneuma_201 parts - Main_Body.stl
│   └── Pneuma_201 parts - Rear_Cover.stl
├── .git/ (excluded)
├── Assembly_Guide.md
├── BOM.md
├── LICENSE.md
├── Print_Settings.md
└── README.md
+------------------------------------------------------------+
```
