import os
from flask import Flask
from dotenv import load_dotenv
from .extensions import db, migrate


def create_app():
    load_dotenv()

    from .config import DevelopmentConfig, TestingConfig, ProductionConfig

    app = Flask(__name__)

    config_name = os.environ.get("APP_ENV", "development")

    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig,
    }

    config_class = config_map.get(config_name, DevelopmentConfig)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)

    from .api import api_bp
    app.register_blueprint(api_bp)

    return app