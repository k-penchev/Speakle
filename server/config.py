import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = Path(os.environ.get("SPEAKLE_DATASET_PATH", ROOT_DIR / "data" / "dataset.csv"))
MODEL_PATH = Path(os.environ.get("SPEAKLE_MODEL_PATH", ROOT_DIR / "models" / "speakle_mlp.npz"))
METADATA_PATH = Path(os.environ.get("SPEAKLE_METADATA_PATH", ROOT_DIR / "models" / "metadata.json"))
HOST = os.environ.get("SPEAKLE_HOST", "0.0.0.0")
PORT = int(os.environ.get("SPEAKLE_PORT", "5000"))
