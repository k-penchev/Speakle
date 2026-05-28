import copy
import threading
import time


def initial_state():
    return {
        "connected": False,
        "updated_at": 0,
        "raw_flex": [0, 0, 0, 0, 0],
        "normalized_flex": [0, 0, 0, 0, 0],
        "prediction": {
            "label": 5,
            "name": "REST",
            "confidence": 0.0,
        },
        "probabilities": [],
        "activations": [],
    }


class LiveState:
    def __init__(self):
        self.lock = threading.Lock()
        self.value = initial_state()

    def snapshot(self):
        with self.lock:
            return copy.deepcopy(self.value)

    def update(self, flex, prediction):
        with self.lock:
            self.value = {
                "connected": True,
                "updated_at": time.time(),
                "raw_flex": list(flex),
                "normalized_flex": prediction["normalized_input"],
                "prediction": {
                    "label": prediction["predicted_label"],
                    "name": prediction["predicted_name"],
                    "confidence": prediction["confidence"],
                },
                "probabilities": prediction["probabilities"],
                "activations": prediction["hidden_layers"],
            }
            return copy.deepcopy(self.value)
