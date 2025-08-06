from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class WheelSpecification(models.Model):
    formNumber = models.CharField(max_length=100, unique=True)
    submittedBy = models.CharField(max_length=100)
    submittedDate = models.DateField()
    fields = models.JSONField()
    status = models.CharField(max_length=20, default='Saved')

    def __str__(self):
        return self.formNumber






