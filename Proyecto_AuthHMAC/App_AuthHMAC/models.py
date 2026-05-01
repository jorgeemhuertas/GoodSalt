from django.db import models

class Usuario(models.Model):
    username = models.CharField(max_length=150, unique=True)
    password_hash = models.CharField(max_length=256)
    salt = models.CharField(max_length=64)
    previous_hash = models.CharField(max_length=256, blank=True, null=True)
    previous_salt = models.CharField(max_length=64, blank=True, null=True)

    def __str__(self):
        return self.username
