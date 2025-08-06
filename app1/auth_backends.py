# app1/auth_backends.py
'''
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

User = get_user_model()

class MobileNumberBackend(ModelBackend):
    def authenticate(self, request, mobile_number=None, password=None, **kwargs):
        try:
            user = User.objects.get(mobile_number=mobile_number)
            if user.check_password(password):
                return user
        except User.DoesNotExist:
            return None
'''