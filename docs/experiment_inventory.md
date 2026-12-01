# Experiment inventory and source provenance

The family-wise notebooks are direct cell-range extractions from the supplied Colab files. They preserve code cells and markdown cells; the introductory markdown identifies the source and original cell range.

| Repository notebook | Source notebook | Original cells |
|---|---|---:|
| 00_dataset_audit_and_lid | Copy_of_XLM_V_Tuktuk_HIEN_LID (1) | 0–24 |
| 01_E0_E1_baseline_basic_normalization | Copy_of_XLM_V_Tuktuk_HIEN_LID (1) | 25–36 |
| 02_E2_language_aware | Copy_of_XLM_V_Tuktuk_HIEN_LID (1) | 37–70 |
| 03_E3a_repeated_character_normalization | Copy_of_XLM_V_Tuktuk_HIEN_LID (1) | 94–105 |
| 04_E3b_spelling_variant_normalization | Hinglish_Ablation_Study_E3b_Onwards | 0–24 |
| 05_E4a_contractions_informal_expressions | Hinglish_Ablation_Study_E3b_Onwards | 25–37 |
| 06_E4b_hashtag_punctuation | Hinglish_Ablation_Study_E3b_Onwards | 38–50 |
| 07_E5_integrated_pipeline | Hinglish_Ablation_Study_E3b_Onwards | 53–85 |
| 08_early_experiment_recovery_and_reporting | Copy_of_XLM_V_Tuktuk_HIEN_LID (1) | 71–93 |
| 09_consolidated_evaluation_and_eda | Copy_of_XLM_V_Tuktuk_HIEN_LID (1) | 106–111 |
| 10_E3b_onwards_artifact_recovery | Hinglish_Ablation_Study_E3b_Onwards | 86–120 |

## Known gaps

- No E6 executable code appears in either supplied notebook.
- E4c is explicitly skipped and is not represented as a trained experiment.
- The notebooks still contain Colab Drive paths and some cross-cell state dependencies.
- A full CLI conversion of training, prediction, evaluation and report generation is a further refactoring step; this deliverable does not invent missing experiment details.
