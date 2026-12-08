from abc import ABC, abstractmethod
from app.user.domain.entities import UserEntity, RefreshTokenEntity
from uuid import UUID
from typing import List

class IUserRepository(ABC):
    @abstractmethod
    def save(self, user: UserEntity) -> UserEntity:
        ...

    @abstractmethod
    def find_by_id(self, id: UUID) -> UserEntity | None:
        ...

    @abstractmethod
    def find_by_email(self, email: str) -> UserEntity | None:
        ...

    @abstractmethod
    def find_by_name(self, name: str) -> UserEntity | None:
        ...

    @abstractmethod
    def list_all(self) -> List[UserEntity]:
        ...

    @abstractmethod
    def verify_by_email(self, email: str) -> bool:
        ...

class IRefreshTokenRepository(ABC):
    @abstractmethod
    def save(self, refresh_token: RefreshTokenEntity) -> RefreshTokenEntity:
        ...

    @abstractmethod
    def find_by_id(self, id: UUID) -> RefreshTokenEntity | None:
        ...

    @abstractmethod
    def list_from_user_id(self, user_id: UUID) -> List[RefreshTokenEntity] | None:
        ...

    @abstractmethod
    def verify_by_user(self, user_id: UUID) -> bool:
        ...

    @abstractmethod
    def verify_active(self, user_id: UUID) -> bool:
        ...

    @abstractmethod
    def delete_by_user_id(self, user_id: UUID) -> None:
        ...