from django.apps import AppConfig


# Make Django load the signal
class InventoryConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'inventory'

    # This tells Django to activate our automatic stock creation.
    def ready(self):
        import inventory.signals