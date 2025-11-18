from minio import Minio

class Storage:
    def __init__(self, app=None):
        self._client = None
        if app is not None:
            self.init_app(app)
    
    def init_app(self, app):
        try: 
            print("Initializing Minio client with endpoint:", app.config["MINIO_SERVER"])
            self._client = Minio(
                endpoint=app.config["MINIO_SERVER"],
                access_key=app.config["MINIO_ACCESS_KEY"],
                secret_key=app.config["MINIO_SECRET_KEY"],
                secure=app.config.get("MINIO_SECURE", True)
            )
            buckets = self._client.list_buckets()
            print("Buckets:", [bucket.name for bucket in buckets])
        except Exception as e:
            print(f"Error initializing Minio client: {e}")
            print("Server:", app.config["MINIO_SERVER"])
            print("Access Key:", app.config["MINIO_ACCESS_KEY"])
            print("Secret Key:", app.config["MINIO_SECRET_KEY"])
            print("Secure:", app.config.get("MINIO_SECURE"))
            self._client = None

        app.storage = self._client

        return app
    
storage = Storage()