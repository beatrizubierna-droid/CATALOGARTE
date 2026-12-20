from django.apps import AppConfig


class CatalogarteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    verbose_name = 'CATALOGARTE'
    name = 'catalogarte'

    def ready(self):
        from . import signals  # noqa: F401
