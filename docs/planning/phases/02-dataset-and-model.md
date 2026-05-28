# Phase 2: Dataset and Model

## Goal

Build the dataset utilities and NumPy MLP pipeline.

## Scope

- Validate `data/dataset.csv`
- Load labels and flex values
- Normalize flex values
- Implement a small NumPy MLP
- Train deterministically
- Save model artifacts
- Load model artifacts
- Expose prediction data for the server and frontend

## Out of Scope

- Flask endpoints
- Frontend visualization
- Arduino firmware changes
- Dataset relabeling
- IMU model input

## Owned Files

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

## Dataset Contract

Input rows:

```text
label,thumb,index,middle,ring,pinky
```

Labels:

```text
0 = HELLO
1 = GOOD
2 = I_LOVE_YOU
3 = CALL_ME
4 = BYE
5 = REST
```

Validation must reject:

- Wrong column counts
- Non-numeric values
- Labels outside `0..5`
- Empty rows
- Missing dataset file

## Model Contract

Inputs:

```text
5
```

Outputs:

```text
6
```

Recommended architecture:

```text
5 -> 8 -> 6
```

Allowed fallback if accuracy is weak:

```text
5 -> 12 -> 6
```

Forward output:

```text
normalized_input
hidden_layers
logits
probabilities
predicted_label
predicted_name
confidence
```

## Training Rules

- Use NumPy only
- Use deterministic seed
- Shuffle samples
- Use softmax cross-entropy
- Save scaler values
- Save label names
- Save model shape
- Print final train accuracy
- Keep functions small and explicit

## Validation

Run:

```text
python -m ml.validate_dataset
python -m ml.train
```

Confirm:

- Dataset validation passes
- Training completes
- Final accuracy is printed
- `models/speakle_mlp.npz` exists
- `models/metadata.json` exists
- One sample from each label can be predicted
- Forward output includes activation data

## Commit

Recommended commits:

```text
feat: add dataset validation utilities
feat: add numpy mlp training pipeline
```

## Exit Criteria

- Model can train from the current dataset
- Model can load without retraining
- Server code can call prediction without knowing training internals
