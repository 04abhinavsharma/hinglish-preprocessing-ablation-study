# Hinglish Code-Mixed Text Preprocessing: An Ablation Study

A modularized repository extracted from the two supplied Google Colab notebooks. The notebooks are retained as the authoritative experiment record; reusable preprocessing and LID-tag helper functions are also exposed under `src/`.

## Research question

How do different preprocessing strategies affect XLM-RoBERTa's performance on binary sarcasm detection in Hindi-English code-mixed social-media text?

## Experiment map

| Notebook | Family | Description |
|---|---|---|
| `00_dataset_audit_and_lid.ipynb` | Data/LID | Dataset and language-distribution audit; token-level LID inference |
| `01_E0_E1_baseline_basic_normalization.ipynb` | E0/E1 | Raw-text baseline and conservative normalization |
| `02_E2_language_aware.ipynb` | E2 | Language-span tags using cached LID predictions |
| `03_E3a_repeated_character_normalization.ipynb` | E3a | Conservative repeated-character normalization |
| `04_E3b_spelling_variant_normalization.ipynb` | E3b | Training-vocabulary candidate generation, review mapping, normalization, classifier |
| `05_E4a_contractions_informal_expressions.ipynb` | E4a | English contraction and informal-expression expansion |
| `06_E4b_hashtag_punctuation.ipynb` | E4b | Hashtag symbol removal and repeated punctuation collapse |
| `07_E5_integrated_pipeline.ipynb` | E5 | Integrated normalization followed by LID-tag transfer |
| `08_early_experiment_recovery_and_reporting.ipynb` | Reporting | Recovery of E0/E1/E2 artifacts and plots |
| `09_consolidated_evaluation_and_eda.ipynb` | Reporting/EDA | Consolidated evaluation and original dataset EDA |
| `10_E3b_onwards_artifact_recovery.ipynb` | Reporting/recovery | E3b-onwards artifact discovery and report recovery |
| `11_E6_explainability.ipynb` | E6 | Integrated Gradients, occlusion, faithfulness, deletion/insertion, agreement and case studies |

**E4c is not included as a model experiment.** The source notebook marks it as skipped due to insufficient emoji coverage. E6 implementation was subsequently supplied in `E6_Explainability_Analysis.ipynb` and is included as notebook 11.

## Model and common settings recorded in the notebooks

- Classifier: `FacebookAI/xlm-roberta-base`
- Task: binary sequence classification (label 0 / label 1)
- Maximum sequence length: 160
- Epochs: 3
- Batch size: 8
- Learning rate: `2e-5`
- Weight decay: `0.01`
- Seed: 42
- LID model: `speedy383079/XLM-V-Tuktuk-HIEN-LID`
- LID categories: HI, EN, NE, OT

The exact TrainingArguments are not identical in every family; consult each notebook's training cell and saved configuration before treating the YAML as a complete run specification.

## Repository layout

```text
.
├── notebooks/                 # Family-wise notebooks split from the supplied Colabs
├── src/
│   ├── data/language_tags.py  # E2 span-to-language-tag helper
│   ├── preprocessing/
│   │   └── transformations.py # E1, E3a, E3b, E4a, E4b, E5 helpers
│   └── explainability/         # E6 methodology and implementation notes
├── config/experiment_config.yaml
├── data/README.md
├── results/
│   ├── Individual_Experiments/  # Consolidated E0–E5 reports and plots
│   ├── Comparisons/             # Cross-experiment comparison plots/tables
│   └── explainability/          # E6 summaries, attributions, case studies and plots
├── docs/
├── requirements.txt
└── .gitignore
```

## Setup

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

For Google Colab, upload/open the relevant notebook and mount Drive as the original notebook does. For local execution, change the hardcoded `ROOT`, `OUTPUT_DIR`, `DRIVE_ROOT`, and related paths to the local project/data locations.

## Data requirements

The original Colabs expect files such as:

- `sarcasm_hinghlish_dataset.csv`
- `train.csv`, `validation.csv`, `test.csv`
- `lid_predictions.pkl`
- E3b's frozen `e3b_spelling_mapping.csv` (for downstream reuse)

See [`data/README.md`](data/README.md). Dataset files, cached LID predictions, spelling maps and model checkpoints are not bundled in this ZIP.

## Running order

1. Run `00_dataset_audit_and_lid.ipynb` if you need to regenerate the LID cache and data analysis.
2. Run the E0/E1 notebook for the baseline and basic normalization.
3. Run E2 using the saved LID predictions.
4. Run E3a and E3b independently from the original fixed splits.
5. Run E4a and E4b independently from their intended source splits.
6. Run E5 after all required transformation artifacts and LID predictions exist.
7. Use the reporting/recovery notebooks to regenerate or inspect artifacts.

Some notebooks assume variables and artifacts created in earlier cells or the original Drive folder. They are separated by family but are not yet fully path-portable standalone pipelines. Do not run recovery notebooks as the first notebook.

## Reusable Python helpers

The functions under `src/` were transcribed from the supplied notebook implementations. In particular, E3b requires the frozen mapping generated using the training split; it is passed as an argument to `e3b_normalize_spelling`. Do not generate or tune that mapping using validation/test text.

Example:

```python
import pandas as pd
from src.preprocessing.transformations import e3b_normalize_spelling

mapping_df = pd.read_csv("path/to/e3b_spelling_mapping.csv")
mapping = dict(zip(mapping_df["rare_word"], mapping_df["candidate_word"]))

normalized_text = e3b_normalize_spelling("example text", mapping)
```

## Reproducibility and caveats

- The notebook cells were retained from the supplied files, with Colab-specific paths and execution context preserved. They have been separated into family-wise notebooks, not rewritten into a completely independent CLI pipeline.
- Some recovery/reporting cells depend on runtime variables or Drive artifacts established elsewhere.
- Inspect the final consolidated metrics file before publishing results; some notebook cells contain historical/hardcoded comparison values.
- The `E5` notebook contains iterations of spelling-map exceptions and LID alignment. The final executed cell sequence in the source Colab should be followed when reproducing its reported run.
- E6 implementation and generated outputs are included. The explainability output folder contains experiment-wise summaries, token-level attribution/occlusion data, faithfulness metrics, case studies and plots. The E6 run labels one model only as `E4`; the available output does not establish whether that checkpoint was E4a or E4b.
- Dependencies are listed without strict pins because the notebooks contain compatibility handling for differing Transformers APIs. For exact reproduction, record and pin the original Colab package versions and runtime (GPU/CUDA included).

## Source notebooks

The notebooks in `notebooks/` were segmented from:
- `Hinglish_Ablation_Study_E3b_Onwards.ipynb`
- `Copy_of_XLM_V_Tuktuk_HIEN_LID (1).ipynb`

The original source notebooks are not duplicated in the repository root.


## E6 explainability

Run `notebooks/11_E6_explainability.ipynb` after the matching model checkpoint and split CSVs are available. The uploaded E6 notebook is configured for an experiment directory named `E4`, model path `/content/drive/MyDrive/test/Models/E4/best_model`, and `MAX_LENGTH=128`. Confirm whether that checkpoint is E4a or E4b before interpreting or comparing its results. See `docs/e6_methodology_status.md` for the exact implementation and caveats.


## Included evaluation outputs

The `results/` directory now contains the supplied consolidated evaluation report:
- `Individual_Experiments/`: experiment-wise metrics, classification reports, confusion matrices and plots for E0–E5.
- `Comparisons/`: cross-experiment metric comparisons and improvement tables.
- `all_test_metrics.csv`, `all_test_metrics.json`, and `all_test_metrics.xlsx`: consolidated test metrics as supplied.

E6 outputs are stored under `results/explainability/E6_Explainability/`, grouped by the experiment labels in the supplied archive (E0, E1, E2, E3_a, E3_b, E4 and E5). They include summary files, faithfulness metrics, predictions, Integrated Gradients and occlusion outputs, case-study tables, and plots.

**E6 checkpoint caveat:** the E6 archive labels one run `E4`. The source E6 notebook configuration also uses the generic identifier `E4`; neither source establishes whether this means E4a or E4b. Do not relabel or compare that E6 result as E4a/E4b until the checkpoint identity is independently confirmed. E6 metrics are based on the samples and procedures recorded in the supplied output files; they should not be treated as a full-test-set accuracy comparison.
