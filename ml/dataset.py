from dataclasses import dataclass
from pathlib import Path

import numpy as np

LABEL_NAMES = ["HELLO", "GOOD", "I_LOVE_YOU", "CALL_ME", "BYE", "REST"]
FLEX_NAMES = ["thumb", "index", "middle", "ring", "pinky"]
DATASET_PATH = Path("data/dataset.csv")


@dataclass(frozen=True)
class Dataset:
    labels: np.ndarray
    flex: np.ndarray


class DatasetError(ValueError):
    pass


def validate_dataset(path=DATASET_PATH):
    rows = _read_rows(Path(path))
    labels = []
    flex = []

    for line_number, row in rows:
        if len(row) != 6:
            raise DatasetError(f"line {line_number}: expected 6 columns, got {len(row)}")

        try:
            label = int(row[0])
        except ValueError as error:
            raise DatasetError(f"line {line_number}: label is not numeric") from error

        if label < 0 or label >= len(LABEL_NAMES):
            raise DatasetError(f"line {line_number}: label {label} is outside 0..5")

        values = []
        for value in row[1:]:
            try:
                values.append(float(value))
            except ValueError as error:
                raise DatasetError(f"line {line_number}: flex value is not numeric") from error

        labels.append(label)
        flex.append(values)

    if not labels:
        raise DatasetError("dataset is empty")

    return Dataset(np.array(labels, dtype=np.int64), np.array(flex, dtype=np.float64))


def load_dataset(path=DATASET_PATH):
    return validate_dataset(path)


def one_hot(labels, class_count=len(LABEL_NAMES)):
    encoded = np.zeros((labels.shape[0], class_count), dtype=np.float64)
    encoded[np.arange(labels.shape[0]), labels] = 1.0
    return encoded


def first_samples_by_label(dataset):
    samples = {}
    for label, flex in zip(dataset.labels, dataset.flex):
        key = int(label)
        if key not in samples:
            samples[key] = flex
    missing = [index for index in range(len(LABEL_NAMES)) if index not in samples]
    if missing:
        names = ", ".join(str(index) for index in missing)
        raise DatasetError(f"missing labels: {names}")
    return samples


def _read_rows(path):
    if not path.exists():
        raise DatasetError(f"missing dataset file: {path}")

    rows = []
    with path.open("r", encoding="utf-8", newline="") as file:
        for line_number, line in enumerate(file, start=1):
            stripped = line.strip()
            if not stripped:
                raise DatasetError(f"line {line_number}: empty row")
            rows.append((line_number, [part.strip() for part in stripped.split(",")]))
    return rows
