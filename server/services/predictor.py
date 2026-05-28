import math

from ml.dataset import FLEX_NAMES, LABEL_NAMES
from ml.model_io import load_model


class PayloadError(ValueError):
    pass


class Predictor:
    def __init__(self, model_path):
        self.model_path = model_path
        self.loaded = load_model(model_path)

    def reload(self):
        self.loaded = load_model(self.model_path)

    def predict(self, flex):
        return self.loaded.predict(flex)


def parse_flex(payload):
    if not isinstance(payload, dict):
        raise PayloadError("expected JSON object")

    if "flex" in payload:
        return normalize_flex(payload["flex"])

    values = []
    for name in FLEX_NAMES:
        key = "little" if name == "pinky" and "pinky" not in payload else name
        if key not in payload:
            raise PayloadError(f"missing {name}")
        values.append(payload[key])
    return normalize_flex(values)


def parse_label(payload):
    if not isinstance(payload, dict):
        raise PayloadError("expected JSON object")
    if "label" not in payload:
        raise PayloadError("missing label")
    if isinstance(payload["label"], bool):
        raise PayloadError("label must be an integer")
    try:
        label = int(payload["label"])
    except (TypeError, ValueError) as error:
        raise PayloadError("label must be an integer") from error
    if label < 0 or label >= len(LABEL_NAMES):
        raise PayloadError("label must be in 0..5")
    return label


def normalize_flex(values):
    if not isinstance(values, list):
        raise PayloadError("flex must be an array")
    if len(values) != len(FLEX_NAMES):
        raise PayloadError("flex must contain exactly five values")

    flex = []
    for value in values:
        if isinstance(value, bool):
            raise PayloadError("flex values must be numeric")
        try:
            numeric = float(value)
        except (TypeError, ValueError) as error:
            raise PayloadError("flex values must be numeric") from error
        if not math.isfinite(numeric):
            raise PayloadError("flex values must be finite")
        flex.append(int(numeric) if numeric.is_integer() else numeric)
    return flex
