from flask import Flask

def create_app(env="development", static_folder="../../static"):
    app = Flask(__name__)
    
    @app.route('/')
    def home():
        return "Hello world!"

    return app