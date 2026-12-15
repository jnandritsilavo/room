import os
import secrets


class Config:
    # Set SECRET_KEY in the environment for any real deployment. Without it, a
    # random key is generated at each start, so sessions end on restart.
    SECRET_KEY = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
