from os import environ, getenv
from dotenv import load_dotenv

load_dotenv()

class Config:
    TESTING = False
    FLASK_SESSION_TYPE = 'filesystem'
    
    ## Por si falla algo de las env variables
    ## print("=== ALL ENVIRONMENT VARIABLES ===")
    ## for key, value in os.environ.items():
    ##     print(f"{key}: {value}")
    
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 10,
        'pool_recycle': 60,
        'pool_pre_ping': True,
    }
    
    ## CORS_RESOURCES = {r"/api/*": {"origins": "https://ejemplo.com"}}  

class ProductionConfig(Config):
    ## Segun la practica, hay que hacer esto:
    ## SQLALCHEMY_ENGINES = { "default" : environ.get("DATABASE_URL") }
    ## Lo siguiente es consistente con la arquitectura actual. Depende de cómo encaremos la clase base para los modelos.
    SECRET_KEY = environ.get(".ENV_SECRET_KEY")
    
    SQLALCHEMY_DATABASE_URI = environ.get("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    ## Verificar en produccion
    CORS_ORIGINS = ["https://grupo41.proyecto2025.linti.unlp.edu.ar"]

class DevelopmentConfig(Config):
    SECRET_KEY = getenv("SECRET_KEY")
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = getenv("SQLALCHEMY_DATABASE_URI")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    CORS_ORIGINS = [environ.get("CORS_ORIGINS", "*")]

class TestingConfig(Config):
    TESTING = True

config = {
    'production': ProductionConfig,
    'development': DevelopmentConfig,
    'testing': TestingConfig
}