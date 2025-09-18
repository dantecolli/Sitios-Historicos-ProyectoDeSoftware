import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TESTING = False
    FLASK_SECRET = 'your_secret_key_here'
    FLASK_SESSION_TYPE = 'filesystem'
    SQLALCHEMY_DATABASE_URI = os.getenv("SQLALCHEMY_DATABASE_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class ProductionConfig(Config):
    pass

class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True

config = {
    'production': ProductionConfig,
    'development': DevelopmentConfig,
    'testing': TestingConfig
}