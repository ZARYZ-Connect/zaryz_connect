from django.apps import AppConfig


class ZARYZ_ConnectApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ZARYZ_Connect_api"

    def ready(self):
        """
        Initialize API documentation when the app is ready
        """
        # Import and register API documentation components
        import ZARYZ_Connect_api.schema  # noqa
