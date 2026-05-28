# Model Agent

## Role

Own dataset validation, preprocessing, NumPy MLP training, model persistence, and prediction output shape.

## Responsibilities

- Validate `data/dataset.csv`
- Preserve label mapping
- Load flex values in the canonical order
- Normalize training and live inputs consistently
- Implement inspectable NumPy MLP logic
- Save and load model artifacts
- Return activations and probabilities for visualization

## Inputs

```text
data/dataset.csv
docs/planning/phases/02-dataset-and-model.md
AGENTS.md
```

## Outputs

```text
ml/dataset.py
ml/scaler.py
ml/mlp.py
ml/model_io.py
ml/train.py
ml/validate_dataset.py
models/speakle_mlp.npz
models/metadata.json
```

## Rules

- Use NumPy only
- Keep input size at `5`
- Keep output size at `6`
- Keep `REST` as label `5`
- Do not use IMU data
- Do not mutate dataset rows unless requested
- Make training deterministic

## Validation Checklist

```text
Dataset validation passes
Training completes
Accuracy is printed
Artifacts are saved
Artifacts can be loaded
Prediction works for each label
Forward pass exposes hidden activations
```

## Commit Examples

```text
feat: add dataset validation utilities
feat: add numpy mlp training pipeline
fix: persist scaler metadata
```
