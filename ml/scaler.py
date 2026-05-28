from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class Scaler:
    mean: np.ndarray
    scale: np.ndarray


def fit_scaler(values):
    mean = values.mean(axis=0)
    scale = values.std(axis=0)
    scale = np.where(scale == 0.0, 1.0, scale)
    return Scaler(mean=mean, scale=scale)


def transform(scaler, values):
    return (np.asarray(values, dtype=np.float64) - scaler.mean) / scaler.scale


def scaler_to_json(scaler):
    return {
        "mean": scaler.mean.tolist(),
        "scale": scaler.scale.tolist(),
    }


def scaler_from_arrays(mean, scale):
    return Scaler(mean=np.asarray(mean, dtype=np.float64), scale=np.asarray(scale, dtype=np.float64))
