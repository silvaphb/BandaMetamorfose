from django.db import models
from uuid import uuid4

class User(models.Model):
    id = models.UUIDField(primary_key=True, editable=False, default=uuid4)
    email = models.CharField(max_length=255)
    password = models.CharField(max_length=64)
    name = models.CharField(max_length=255, blank=True, default='')
    instrument = models.CharField(max_length=255, blank=True, default='')
    funcao = models.CharField(max_length=255, blank=True, default='')
    city = models.CharField(max_length=255, blank=True, default='')
    first_on = models.CharField(max_length=255, blank=True, default='')
    years_old = models.IntegerField(default=0)
    avatar_url = models.TextField(blank=True, default='')
    biotext = models.TextField(blank=True, default='')
    description = models.TextField(blank=True, default='')
    ins = models.JSONField(blank=True, default=list)
    social_link = models.TextField(blank=True, default='')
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