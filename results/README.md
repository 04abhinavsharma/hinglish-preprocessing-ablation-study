# Results

## Consolidated evaluation

- `Individual_Experiments/`: per-experiment metrics, classification reports, confusion matrices and figures for E0–E5.
- `Comparisons/`: metric comparison figures and tables.
- `all_test_metrics.csv`, `all_test_metrics.json`, `all_test_metrics.xlsx`: consolidated test metrics from the supplied report archive.

## Explainability (E6)

- `explainability/E6_Explainability/`: experiment-wise E6 summaries, predictions, Integrated Gradients, occlusion, faithfulness metrics, case studies and plots.
- Experiment labels are preserved exactly as supplied, including `E3_a`, `E3_b`, and `E4`.
- The E4 checkpoint identity is unresolved (E4a vs E4b); do not infer it from the folder name.
- E6 outputs describe the sampled explainability analyses and are not interchangeable with full test-set classification metrics.

All files in these folders were imported from the supplied archives without regenerating or modifying their numerical contents.
