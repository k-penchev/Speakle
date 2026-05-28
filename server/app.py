from flask import Flask

from server import config
from server.routes.api import create_api_blueprint
from server.routes.pages import create_pages_blueprint
from server.services.predictor import Predictor
from server.state import LiveState


def create_app():
    app = Flask(
        __name__,
        template_folder=str(config.ROOT_DIR / "web" / "templates"),
        static_folder=str(config.ROOT_DIR / "web" / "static"),
        static_url_path="/static",
    )
    live_state = LiveState()
    predictor = Predictor(config.MODEL_PATH)
    app.register_blueprint(create_pages_blueprint())
    app.register_blueprint(create_api_blueprint(live_state, predictor, config))
    return app


app = create_app()


if __name__ == "__main__":
    app.run(host=config.HOST, port=config.PORT)
