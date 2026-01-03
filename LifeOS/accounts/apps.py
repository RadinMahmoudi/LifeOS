from django.apps import AppConfig


class AccountsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'
    verbose_name = 'حساب‌های کاربری'

    def ready(self):
        # Import signals to ensure default activity types and note categories are created on user creation
        try:
            import accounts.signals  # noqa: F401
        except Exception:
            pass

