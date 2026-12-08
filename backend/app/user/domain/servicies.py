from abc import ABC, abstractmethod
from app.user.domain.entities import UserEntity

class ITokenService(ABC):
    @abstractmethod
    def generate_access_token(self, user: UserEntity) -> str:
        ...

    @abstractmethod
    def generate_refresh_token(self, user: UserEntity) -> str:
        ...

    @abstractmethod
    def decode_token(self, token: str) -> dict:
        ...

class ICryptoHashService(ABC):
    @abstractmethod
    def hash(self, raw_password: str) -> str:
        ...

    @abstractmethod
    def verify_hashes(self, raw_password: str, hashed_password: str) -> bool:
        ...