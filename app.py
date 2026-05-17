import logging
import os
from flask import Flask, render_template, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_wtf.csrf import CSRFProtect, CSRFError
from config import config_map

db = SQLAlchemy()
login_manager = LoginManager()
migrate = Migrate()


class ApiError(Exception):
    def __init__(self, message, status_code=400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'dev')

    app = Flask(__name__)
    app.config.from_object(config_map.get(config_name, config_map['dev']))

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    csrf = CSRFProtect()
    csrf.init_app(app)
    login_manager.login_view = 'account.login'
    login_manager.login_message_category = 'info'

    # Logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s [%(levelname)s] %(name)s: %(message)s'
    )
    app.logger.info('Starting Genesis in %s mode', config_name)

    # Ensure vault directory exists
    os.makedirs(app.config['VAULT_PATH'], exist_ok=True)

    # Centralized error handlers
    @app.errorhandler(404)
    def not_found(_e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(403)
    def forbidden(_e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(500)
    def server_error(e):
        app.logger.error('Internal server error: %s', e)
        return render_template('errors/500.html'), 500

    @app.errorhandler(CSRFError)
    def csrf_error(_e):
        return jsonify({'error': 'CSRF token missing or invalid'}), 400

    @app.errorhandler(ApiError)
    def api_error(e):
        return jsonify({'error': e.message}), e.status_code

    # Register blueprints
    from routes.home import home_bp
    from routes.account import account_bp
    from routes.wizard import wizard_bp
    from routes.vault import vault_bp
    from routes.api_v1 import api_bp

    app.register_blueprint(home_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(wizard_bp)
    app.register_blueprint(vault_bp)
    app.register_blueprint(api_bp, url_prefix='/api/v1')

    # User loader for Flask-Login
    from models.user_account import UserAccount

    @login_manager.user_loader
    def load_user(user_id):
        return UserAccount.query.get(user_id)

    return app
