import json
import time

from flask import Blueprint, Response, jsonify, request, stream_with_context

from ml.dataset import DatasetError
from server.services.predictor import PayloadError, parse_flex
from server.services.training import append_sample, train_from_dataset


def create_api_blueprint(live_state, predictor, config):
    blueprint = Blueprint("api", __name__)

    @blueprint.get("/api/state")
    def state():
        return jsonify(live_state.snapshot())

    @blueprint.get("/api/events")
    def events():
        return Response(stream_with_context(event_stream(live_state)), mimetype="text/event-stream")

    @blueprint.post("/api/data")
    @blueprint.post("/data")
    def data():
        payload = request.get_json(silent=True)
        try:
            flex = parse_flex(payload)
            prediction = predictor.predict(flex)
            state_value = live_state.update(flex, prediction)
        except PayloadError as error:
            return error_response(error)
        return jsonify({"ok": True, "state": state_value})

    @blueprint.post("/api/collect")
    @blueprint.post("/collect")
    def collect():
        payload = request.get_json(silent=True)
        try:
            sample = append_sample(payload, config.DATASET_PATH)
        except PayloadError as error:
            return error_response(error)
        return jsonify({"ok": True, "sample": sample})

    @blueprint.post("/api/retrain")
    def retrain():
        try:
            result = train_from_dataset(config.DATASET_PATH, config.MODEL_PATH, config.METADATA_PATH)
            predictor.reload()
        except DatasetError as error:
            return error_response(error)
        return jsonify({"ok": True, "result": result})

    return blueprint


def event_stream(live_state):
    while True:
        payload = json.dumps(live_state.snapshot())
        yield f"data: {payload}\n\n"
        time.sleep(1)


def error_response(error, status=400):
    return jsonify({"ok": False, "error": str(error)}), status
