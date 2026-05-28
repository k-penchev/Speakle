from dataclasses import dataclass

import numpy as np

from ml.dataset import LABEL_NAMES
from ml.scaler import transform


@dataclass(frozen=True)
class Mlp:
    weights: list
    biases: list


def create_mlp(layer_sizes, rng):
    weights = []
    biases = []
    for input_size, output_size in zip(layer_sizes[:-1], layer_sizes[1:]):
        limit = np.sqrt(6.0 / (input_size + output_size))
        weights.append(rng.uniform(-limit, limit, size=(input_size, output_size)))
        biases.append(np.zeros(output_size, dtype=np.float64))
    return Mlp(weights=weights, biases=biases)


def forward_arrays(model, normalized_input):
    values = np.asarray(normalized_input, dtype=np.float64)
    hidden_layers = []
    current = values
    for weights, bias in zip(model.weights[:-1], model.biases[:-1]):
        current = np.tanh(current @ weights + bias)
        hidden_layers.append(current)
    logits = current @ model.weights[-1] + model.biases[-1]
    probabilities = softmax(logits)
    return hidden_layers, logits, probabilities


def predict(model, scaler, flex):
    normalized = transform(scaler, np.asarray(flex, dtype=np.float64))
    hidden_layers, logits, probabilities = forward_arrays(model, normalized)
    predicted_label = int(np.argmax(probabilities))
    confidence = float(probabilities[predicted_label])
    return {
        "normalized_input": normalized.tolist(),
        "hidden_layers": [layer.tolist() for layer in hidden_layers],
        "logits": logits.tolist(),
        "probabilities": probabilities.tolist(),
        "predicted_label": predicted_label,
        "predicted_name": LABEL_NAMES[predicted_label],
        "confidence": confidence,
    }


def train_mlp(inputs, labels, hidden_size=12, epochs=2500, learning_rate=0.03, seed=7):
    rng = np.random.default_rng(seed)
    model = create_mlp([inputs.shape[1], hidden_size, len(LABEL_NAMES)], rng)
    targets = np.zeros((labels.shape[0], len(LABEL_NAMES)), dtype=np.float64)
    targets[np.arange(labels.shape[0]), labels] = 1.0

    for _ in range(epochs):
        order = rng.permutation(inputs.shape[0])
        shuffled_inputs = inputs[order]
        shuffled_targets = targets[order]
        hidden = np.tanh(shuffled_inputs @ model.weights[0] + model.biases[0])
        logits = hidden @ model.weights[1] + model.biases[1]
        probabilities = softmax(logits)
        batch_size = float(shuffled_inputs.shape[0])
        output_delta = (probabilities - shuffled_targets) / batch_size
        weight_2_grad = hidden.T @ output_delta
        bias_2_grad = output_delta.sum(axis=0)
        hidden_delta = (output_delta @ model.weights[1].T) * (1.0 - hidden * hidden)
        weight_1_grad = shuffled_inputs.T @ hidden_delta
        bias_1_grad = hidden_delta.sum(axis=0)
        model.weights[1] -= learning_rate * weight_2_grad
        model.biases[1] -= learning_rate * bias_2_grad
        model.weights[0] -= learning_rate * weight_1_grad
        model.biases[0] -= learning_rate * bias_1_grad

    return model


def accuracy(model, inputs, labels):
    _, _, probabilities = forward_arrays(model, inputs)
    predictions = np.argmax(probabilities, axis=1)
    return float((predictions == labels).mean())


def softmax(values):
    values = np.asarray(values, dtype=np.float64)
    shifted = values - np.max(values, axis=-1, keepdims=True)
    exponentials = np.exp(shifted)
    return exponentials / exponentials.sum(axis=-1, keepdims=True)
