import os
import shutil
import tempfile
from pathlib import Path


def main():
    with tempfile.TemporaryDirectory() as directory:
        paths = prepare_paths(Path(directory))
        os.environ["SPEAKLE_DATASET_PATH"] = str(paths["dataset"])
        os.environ["SPEAKLE_MODEL_PATH"] = str(paths["model"])
        os.environ["SPEAKLE_METADATA_PATH"] = str(paths["metadata"])

        from server.app import app

        client = app.test_client()
        check_get(client, "/")
        check_get(client, "/api/state")
        check_event(client)
        check_post(client, "/api/data", {"thumb": 543, "index": 1306, "middle": 1487, "ring": 1472, "pinky": 1590})
        check_post(client, "/data", {"flex": [1267, 1295, 1417, 1498, 1648]})
        check_post(client, "/api/collect", {"label": 5, "flex": [1267, 1295, 1417, 1498, 1648]})
        check_post(client, "/collect", {"label": 0, "flex": [543, 1306, 1487, 1472, 1590]})
        check_post(client, "/api/retrain", {})
        check_bad_post(client, "/api/data", {"flex": [1, 2, 3]})
        check_bad_post(client, "/api/collect", {"label": True, "flex": [1, 2, 3, 4, 5]})
        print("Server smoke checks passed")


def prepare_paths(directory):
    root = Path(__file__).resolve().parents[1]
    paths = {
        "dataset": directory / "dataset.csv",
        "model": directory / "speakle_mlp.npz",
        "metadata": directory / "metadata.json",
    }
    shutil.copy(root / "data" / "dataset.csv", paths["dataset"])
    shutil.copy(root / "models" / "speakle_mlp.npz", paths["model"])
    shutil.copy(root / "models" / "metadata.json", paths["metadata"])
    return paths


def check_get(client, path):
    response = client.get(path)
    require(response.status_code == 200, f"{path} returned {response.status_code}")
    return response


def check_event(client):
    response = client.get("/api/events", buffered=False)
    require(response.status_code == 200, "/api/events did not start")
    chunk = next(response.response).decode("utf-8")
    response.close()
    require(chunk.startswith("data: "), "/api/events did not emit state")


def check_post(client, path, payload):
    response = client.post(path, json=payload)
    require(response.status_code == 200, f"{path} returned {response.status_code}")
    body = response.get_json()
    require(body and body.get("ok") is True, f"{path} returned unsuccessful JSON")
    return body


def check_bad_post(client, path, payload):
    response = client.post(path, json=payload)
    require(response.status_code == 400, f"{path} accepted invalid payload")
    body = response.get_json()
    require(body and body.get("ok") is False and body.get("error"), f"{path} returned unclear error")


def require(condition, message):
    if not condition:
        raise SystemExit(message)


if __name__ == "__main__":
    main()
