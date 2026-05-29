from django.apps import AppConfig

class NewsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'news'

    def ready(self):
        # импорт сигналов для отправки писем при создании пользователей и постов
        import news.signals  # noqa
