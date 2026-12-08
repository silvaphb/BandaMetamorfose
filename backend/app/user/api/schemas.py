from ninja import Schema
from app.user.application.dtos import UserInDTO, LoginInDTO, UserUpdateDTO
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserIn(Schema):
    email: str
    password: str

    def to_dto(self) -> UserInDTO:
        return UserInDTO(
            email=self.email,
            password=self.password
        )

class UserOut(Schema):
    id: UUID
    email: str
    password: str
    created_at: datetime

    @staticmethod
    def from_domain(entity):
        return UserOut(
            id=entity.id,
            email=entity.email,
            password=entity.password,
            created_at=entity.created_at
        )

class UserUpdate(Schema):
    email: Optional[str] = None
    password: Optional[str] = None

    def to_dto(self):
        return UserUpdateDTO(
            email=self.email,
            password=self.password
        )

class LoginIn(Schema):
    email: str
    password: str

    def to_dto(self) -> LoginInDTO:
        return LoginInDTO(
            email=self.email,
            password=self.password
        )

class LoginOut(Schema):
    access_token: str
    refresh_token: str

    @staticmethod
    def from_domain(entity):
        return LoginOut(
            access_token=entity.access_token,
            refresh_token=entity.refresh_token
        )

class RefreshTokenOut(Schema):
    access_token: str

    @staticmethod
    def from_domain(entity):
        return RefreshTokenOut(
            access_token=entity.access_token
        )