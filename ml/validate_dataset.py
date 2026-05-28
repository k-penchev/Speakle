from ml.dataset import LABEL_NAMES, load_dataset


def main():
    dataset = load_dataset()
    print(f"Dataset validation passed: {dataset.flex.shape[0]} rows")
    for label, name in enumerate(LABEL_NAMES):
        count = int((dataset.labels == label).sum())
        print(f"{label} {name}: {count}")


if __name__ == "__main__":
    main()
