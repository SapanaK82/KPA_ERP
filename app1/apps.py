from django.apps import AppConfig
from django.db.utils import IntegrityError
from django.contrib.auth import get_user_model
'''
class App1Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app1'

    def ready(self):
        from django.db import OperationalError
        User = get_user_model()

        default_mobile = '8877909090'
        default_password = "admin_123"

        try:
            if not User.objects.filter(mobile_number=default_mobile).exists():
                try:
                    User.objects.create_user(
                        mobile_number=default_mobile,
                        password=default_password,
                        is_staff=True,
                        is_superuser=True
                    )
                    print(f"Default admin user created: {default_mobile}")
                except IntegrityError:
                    print("Integrity error while creating default user.")
        except OperationalError:
            print("Database not ready yet — skipping default user creation.")
'''