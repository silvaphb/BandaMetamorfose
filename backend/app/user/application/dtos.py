from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserInDTO(BaseModel):
    email: str
    password: str

class UserOutDTO(BaseModel):
    id: UUID
    email: str
    password: str
    created_at: datetime

    @classmethod
    def from_domain(cls, entity):
        return cls(
            id=entity.id,
            email=entity.email,
            password=entity.password,
            created_at=entity.created_at
        )

class UserUpdateDTO(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None

class LoginInDTO(BaseModel):
    email: str
    password: str

class LoginOutDTO(BaseModel):
    access_token: str
    refresh_token: str

class RefreshTokenOutDTO(BaseModel):
    access_token: str