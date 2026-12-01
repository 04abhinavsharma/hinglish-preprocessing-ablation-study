# E6 explainability — source implementation added

The executable implementation is in `notebooks/11_E6_explainability.ipynb`; the original upload is preserved in `source_notebooks/E6_Explainability_Analysis.ipynb`.

| Measure | Implemented operational procedure |
|---|---|
| Integrated Gradients | Captum IG over input embeddings; PAD-embedding baseline; predicted-class target; 16 steps |
| IG sample | Fixed stratified sample of up to 100 test rows; seed 42 |
| Occlusion | Single-token masking; original predicted-class confidence drop; 30 rows |
| Comprehensiveness | Confidence before minus confidence after masking top 20% IG-ranked non-special tokens |
| Sufficiency difference | Confidence before minus confidence when only top 20% IG-ranked non-special tokens are retained |
| Deletion AOPC | Mean confidence drop over sequential deletion steps; tokens ordered by absolute IG |
| Insertion AOPC | Mean confidence gain over sequential insertion steps; tokens ordered by absolute IG |
| IG–occlusion Spearman | Spearman correlation between absolute token-level scores on aligned examples |
| Top-k overlap | Top-5 feature-set overlap between absolute IG and occlusion rankings |

## Configuration inherited from the uploaded notebook

- Experiment identifier: `E4`
- Model: loaded from `/content/drive/MyDrive/test/Models/E4/best_model`
- Splits: `/content/drive/MyDrive/test/{train,validation,test}.csv`
- E6 maximum sequence length: 128
- IG: up to 100 examples, 16 steps
- Occlusion and faithfulness: 30 examples
- Salient feature fraction: 20%
- Deletion/insertion step size: 20% of valid tokens
- Correct/incorrect case studies: up to 10 of each

## Before running

Confirm that the `E4` checkpoint and CSV splits are the intended matching experiment. The notebook does not establish whether `E4` means E4a or E4b. For another family, change `EXPERIMENT` and `MODEL_PATH` to that family's actual checkpoint, and use the matching split CSVs with identical row ordering. Keep the fixed sample-index file when comparing models on the same test rows.

## Interpretation and limitations

- IG positive/negative values indicate support/opposition to the model's predicted class.
- Occlusion scores are original predicted-class confidence minus confidence after masking one token.
- Larger comprehensiveness indicates a greater confidence drop after salient-token removal.
- Smaller magnitude of sufficiency difference indicates that the retained salient tokens preserve more of the original confidence.
- The PAD baseline is used with the original attention mask; this keeps baseline positions attended.
- Masking or UNK replacement may create out-of-distribution inputs.
- The supplied AOPC implementation computes a mean of step-wise confidence changes, not a separately trapezoid-integrated curve area. Report the implementation's operational definition accurately.
- These metrics evaluate properties of the model's explanations; they do not prove that the model's reasoning is human-like or causally correct.
- Running the notebook is required to produce numerical E6 results; none are inferred or fabricated here.
