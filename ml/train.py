from ml.dataset import LABEL_NAMES, first_samples_by_label, load_dataset
from ml.mlp import accuracy, train_mlp
from ml.model_io import load_model, save_model
from ml.scaler import fit_scaler, transform


def main():
    dataset = load_dataset()
    scaler = fit_scaler(dataset.flex)
    normalized = transform(scaler, dataset.flex)
    model = train_mlp(normalized, dataset.labels)
    train_accuracy = accuracy(model, normalized, dataset.labels)
    save_model(model, scaler, train_accuracy)
    loaded = load_model()
    print(f"Final train accuracy: {train_accuracy:.4f}")
    for label, flex in first_samples_by_label(dataset).items():
        result = loaded.predict(flex)
        name = LABEL_NAMES[label]
        predicted = result["predicted_name"]
        confidence = result["confidence"]
        print(f"{label} {name}: {predicted} {confidence:.4f}")
    sample = loaded.predict(dataset.flex[0])
    keys = ", ".join(sample.keys())
    print(f"Forward output: {keys}")


if __name__ == "__main__":
    main()
