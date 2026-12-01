# E6 explainability

The executable source for E6 is `notebooks/11_E6_explainability.ipynb`. The original uploaded notebook is preserved at `source_notebooks/E6_Explainability_Analysis.ipynb`.

## What the supplied implementation does

- **Integrated Gradients (IG):** Captum `IntegratedGradients` on the model input-embedding layer; baseline is the PAD-token embedding sequence; target is the model's predicted class; 16 integration steps.
- **IG sample:** A fixed, stratified sample of up to 100 test examples, selected with random seed 42 and persisted as `fixed_100_test_indices.json`.
- **Occlusion:** Mask one non-special token at a time with the tokenizer mask token (UNK fallback); score is the decrease in confidence for the original predicted class. It runs on the first 30 examples of the fixed sample.
- **Faithfulness:** Uses the absolute IG ranking and the top 20% of non-special tokens. Comprehensiveness masks the top-ranked tokens; sufficiency difference retains only those tokens. Deletion and insertion perturb tokens in batches of 20% of ranked positions.
- **Agreement:** Spearman rank correlation and top-5 overlap between absolute IG and absolute occlusion scores, only where token sequences align exactly.
- **Case studies:** Saves up to 10 correct and 10 incorrect examples, ranked by confidence, with IG plots.

## Important source-specific configuration

The uploaded notebook is currently configured with `EXPERIMENT = "E4"`, model path `/content/drive/MyDrive/test/Models/E4/best_model`, data directory `/content/drive/MyDrive/test`, and `MAX_LENGTH = 128`. Change these paths and the experiment identifier only after confirming the matching model checkpoint and split files. The E6 input length of 128 is the value in the supplied notebook; it differs from the 160-token setting used in some classifier training notebooks.

The notebook stores outputs under `test/E6_Explainability/E4/`. The fixed sample index file is shared under `test/E6_Explainability/fixed_100_test_indices.json`, ensuring the same selected test examples can be reused when running other experiments against the same test-row ordering.

## Interpretation

- Positive IG scores support the predicted class; negative scores oppose it.
- Positive occlusion scores indicate that masking a token reduced confidence in the original predicted class. Negative values indicate confidence increased after masking.
- Larger comprehensiveness means removing the selected salient tokens caused a larger confidence drop.
- Smaller absolute sufficiency difference means the selected tokens alone retain more of the original predicted-class confidence.
- Larger deletion drops and insertion gains generally indicate that the attribution ranking places influential tokens earlier.

## Caveats to report

1. The baseline is PAD embeddings while the original attention mask is retained. Thus, baseline positions remain attended; this is the exact supplied implementation, not a claim that it is the only or universally preferred IG baseline.
2. Masking/UNK perturbations can create out-of-distribution text.
3. The notebook's AOPC fields are implemented as mean confidence drops/gains across perturbation steps (rather than a separately normalized trapezoidal integral). Preserve this operational definition when reporting these results.
4. The notebook uses the predicted class as the target for each example, not always the ground-truth class.
5. The notebook is configured for the experiment folder named `E4`. Confirm whether this checkpoint corresponds to E4a or E4b before describing it more specifically.
6. E6 outputs are generated when the notebook is run; the uploaded notebook itself does not contain precomputed E6 metric results.
