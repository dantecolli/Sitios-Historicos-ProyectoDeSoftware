from os import environ, getenv
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TESTING = False
    SECRET_KEY = getenv("SECRET_KEY")  # ✅ lee del .env

    FLASK_SESSION_TYPE = 'filesystem'
    
    print("=== ALL ENVIRONMENT VARIABLES ===")
    for key, value in os.environ.items():
        print(f"{key}: {value}")

class ProductionConfig(Config):
    ## Segun la practica, hay que hacer esto:
    ## SQLALCHEMY_ENGINES = { "default" : environ.get("DATABASE_URL") }
    ## Lo siguiente es consistente con la arquitectura actual. Depende de cómo encaremos la clase base para los modelos.
    SQLALCHEMY_DATABASE_URI = environ.get("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = getenv("SQLALCHEMY_DATABASE_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False


class TestingConfig(Config):
    TESTING = True

config = {
    'production': ProductionConfig,
    'development': DevelopmentConfig,
    'testing': TestingConfig
}