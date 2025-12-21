from flask import Flask
from .config import Config
from .extensions import db, migrate, jwt

def create_app(config_overrides=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    #  支持测试时覆盖配置
    if config_overrides:
        app.config.update(config_overrides)

    db.init_app(app)

    from . import models  # noqa: F401

    migrate.init_app(app, db)
    jwt.init_app(app)

    from .routes.auth import bp as auth_bp
    from .routes.tasks import bp as tasks_bp

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(tasks_bp, url_prefix="/api/tasks")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app
