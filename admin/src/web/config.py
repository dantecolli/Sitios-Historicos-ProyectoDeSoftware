class Config:
    TESTING = False
    FLASK_SECRET = 'your_secret_key_here'
    FLASK_SESSION_TYPE = 'filesystem'

class ProductionConfig(Config):
    pass

class DevelopmentConfig(Config):
    pass

class TestingConfig(Config):
    TESTING = True

config = {
    'production': ProductionConfig,
    'development': DevelopmentConfig,
    'testing': TestingConfig
}