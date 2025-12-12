from django.apps import AppConfig


class RbasConfig(AppConfig):
    name = 'RBAS'

    def ready(self):
        import RBAS.signals
