from ml.dataset import load_dataset
from ml.mlp import accuracy, train_mlp
from ml.model_io import save_model
from ml.scaler import fit_scaler, transform
from server.services.predictor import parse_flex, parse_label


def append_sample(payload, dataset_path):
    label = parse_label(payload)
    flex = parse_flex(payload)
    dataset_path.parent.mkdir(parents=True, exist_ok=True)
    row = ",".join([str(label), *[format_flex(value) for value in flex]])
    with dataset_path.open("a", encoding="utf-8", newline="") as file:
        file.write(row + "\n")
    return {"label": label, "flex": flex}


def train_from_dataset(dataset_path, model_path, metadata_path):
    dataset = load_dataset(dataset_path)
    scaler = fit_scaler(dataset.flex)
    normalized = transform(scaler, dataset.flex)
    model = train_mlp(normalized, dataset.labels)
    train_accuracy = accuracy(model, normalized, dataset.labels)
    save_model(model, scaler, train_accuracy, model_path, metadata_path)
    return {
        "rows": int(dataset.flex.shape[0]),
        "train_accuracy": train_accuracy,
    }


def format_flex(value):
    numeric = float(value)
    return str(int(numeric)) if numeric.is_integer() else str(numeric)
