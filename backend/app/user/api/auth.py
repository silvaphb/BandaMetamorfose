from typing import Any
from django.http import HttpRequest
from ninja.security import HttpBearer
from app.user.domain.exceptions import NotFoundUserException
from config.settings import JWT_SECRET_KEY, JWT_ALGORITHM
from app.user.infrastructure.models import User
import jwt

class Authentication(HttpBearer):
    def authenticate(self, request: HttpRequest, token: str) -> Any | None:
        try:
            decoded = jwt.decode(
                token,
                key=JWT_SECRET_KEY,
                algorithms=JWT_ALGORITHM
            )
            user = User.objects.get(id=decoded['sub'])
            if not user:
                raise NotFoundUserException('not found user with this informations')

            return user
        except jwt.DecodeError:
            return None