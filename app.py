# app.py
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
bcrypt = Bcrypt()
login_manager = LoginManager()
login_manager.login_view = 'main.login'

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    from routes import main
    app.register_blueprint(main)

    # Create the tables once the models (imported by routes) are known.
    with app.app_context():
        db.create_all()

    return app

if __name__ == '__main__':
    # Load this file as the "app" module so that routes.py and models.py
    # share the same db, bcrypt and login_manager objects.
    import app as application
    application.create_app().run(debug=True)
