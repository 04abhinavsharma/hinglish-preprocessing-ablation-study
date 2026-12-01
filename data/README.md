# Data

Place the original dataset and fixed split CSVs here when running outside Colab.

Expected root-level files (unless paths are changed in the notebooks):
- `sarcasm_hinghlish_dataset.csv`
- `train.csv`
- `validation.csv`
- `test.csv`
- `lid_predictions.pkl` (cached token-level LID spans)

The notebooks originally use `/content/drive/MyDrive/Hinglish_Ablation_Study`. Update their `ROOT`/`OUTPUT_DIR` variables for a local run. Do not commit the dataset or LID cache unless you have permission to redistribute them.
