# Results inventory and provenance

The repository results were populated from two user-supplied ZIP archives on 2026-12-01.

## Overall evaluation report

Imported to `results/` from `09_Overall_Evaluation_Report`:
- `Individual_Experiments/` (E0, E1, E2, E3a, E3b, E4a, E4b, E5)
- `Comparisons/`
- `all_test_metrics.csv`, `all_test_metrics.json`, `all_test_metrics.xlsx`
- `overall_report_summary.json`

## E6 explainability

Imported to `results/explainability/E6_Explainability/` from `E6_Explainability`:
- Experiment folders: E0, E1, E2, E3_a, E3_b, E4, E5
- Summary CSV/JSON files, faithfulness metrics, predictions, Integrated Gradients and occlusion outputs, case-study tables and plots.
- Shared `fixed_100_test_indices.json`.

## Important interpretation caveat

E6 uses a generic `E4` experiment identifier. The E6 notebook configuration points to a model directory named `E4`, and the archive does not establish whether this is the E4a or E4b checkpoint. The label is therefore preserved as `E4`; it must not be silently mapped to either family.

The imported files are preserved as supplied. No metrics or plots were regenerated during repository assembly.
