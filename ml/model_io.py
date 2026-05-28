import json
from pathlib import Path

import numpy as np

from ml.dataset import FLEX_NAMES, LABEL_NAMES
from ml.mlp import Mlp, predict
from ml.scaler import scaler_from_arrays, scaler_to_json

MODEL_PATH = Path("models/speakle_mlp.npz")
METADATA_PATH = Path("models/metadata.json")


def save_model(model, scaler, accuracy, model_path=MODEL_PATH, metadata_path=METADATA_PATH):
    model_path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    np.savez(
        model_path,
        weight_0=model.weights[0],
        bias_0=model.biases[0],
        weight_1=model.weights[1],
        bias_1=model.biases[1],
        scaler_mean=scaler.mean,
        scaler_scale=scaler.scale,
    )
    metadata = {
        "input_names": FLEX_NAMES,
        "label_names": LABEL_NAMES,
        "input_size": len(FLEX_NAMES),
        "output_size": len(LABEL_NAMES),
        "hidden_layers": [int(model.biases[0].shape[0])],
        "scaler": scaler_to_json(scaler),
        "train_accuracy": accuracy,
    }
    metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")


def load_model(model_path=MODEL_PATH):
    data = np.load(model_path)
    model = Mlp(
        weights=[data["weight_0"], data["weight_1"]],
        biases=[data["bias_0"], data["bias_1"]],
    )
    scaler = scaler_from_arrays(data["scaler_mean"], data["scaler_scale"])
    return LoadedModel(model=model, scaler=scaler)


class LoadedModel:
    def __init__(self, model, scaler):
        self.model = model
        self.scaler = scaler

    def predict(self, flex):
        return predict(self.model, self.scaler, flex)
