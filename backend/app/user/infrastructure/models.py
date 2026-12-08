from django.db import models
from uuid import uuid4

class User(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid4)
    email = models.CharField(max_length=255)
    password = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'users'

class RefreshToken(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid4)
    token = models.CharField()
    user = models.ForeignKey(
        'user.User',
        on_delete=models.CASCADE
    )
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'refresh_tokens'