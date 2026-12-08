from django.contrib import admin
from app.user.infrastructure.models import User, RefreshToken

admin.site.register(User)
admin.site.register(RefreshToken)