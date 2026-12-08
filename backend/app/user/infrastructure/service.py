from app.user.domain.entities import UserEntity
from app.user.domain.servicies import ITokenService, ICryptoHashService
from datetime import datetime, timezone, timedelta
from app.user.domain.exceptions import InvalidRefreshTokenException
from config.settings import JWT_SECRET_KEY, JWT_ALGORITHM, JWT_ACCESS_TOKEN_MINUTES, JWT_REFRESH_TOKEN_MINUTES
import jwt
from passlib.context import CryptContext

class TokenService(ITokenService):
    def generate_access_token(self, user: UserEntity) -> str:
        payload = {
            'sub': str(user.id),
            'email': user.email,
            'exp': datetime.now(timezone.utc) + timedelta(minutes=JWT_ACCESS_TOKEN_MINUTES)
        }
        token = jwt.encode(
            payload=payload,
            key=JWT_SECRET_KEY,
            algorithm=JWT_ALGORITHM
        )
        return token

    def generate_refresh_token(self, user: UserEntity) -> str:
        payload = {
            'sub': str(user.id),
            'exp': datetime.now(timezone.utc) + timedelta(minutes=JWT_REFRESH_TOKEN_MINUTES)
        }
        token = jwt.encode(
            payload=payload,
            key=JWT_SECRET_KEY,
            algorithm=JWT_ALGORITHM
        )
        return token

    def decode_token(self, token: str) -> dict:
        try:
            return jwt.decode(
                token,
                key=JWT_SECRET_KEY,
                algorithms=JWT_ALGORITHM
            )
        except jwt.DecodeError:
            raise InvalidRefreshTokenException('invalid refresh token')

crypto_context = CryptContext(['bcrypt'])

class CryptoHashService(ICryptoHashService):
    def hash(self, raw_password: str) -> str:
        return crypto_context.hash(raw_password)

    def verify_hashes(self, raw_password: str, hashed_password: str) -> bool:
        return crypto_context.verify(raw_password, hashed_password)