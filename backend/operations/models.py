from django.db import models

# Create your models here.
class Users:
    email = models.CharField(max_length=100, unique=True)
    phone = models.IntegerField(unique=True)
    password = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(blank=True)
    