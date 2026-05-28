from pathlib import Path

from flask import Blueprint, Response, current_app, render_template


def create_pages_blueprint():
    blueprint = Blueprint("pages", __name__)

    @blueprint.get("/")
    def index():
        template_path = Path(current_app.template_folder) / "index.html"
        if template_path.exists():
            return render_template("index.html")
        return Response("<!doctype html><title>Speakle</title><h1>Speakle</h1>", mimetype="text/html")

    return blueprint
