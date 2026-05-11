from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    phone = models.CharField(max_length=30, blank=True)
    address = models.TextField(blank=True)
    is_customer = models.BooleanField(default=True)
