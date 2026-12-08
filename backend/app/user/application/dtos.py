from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserInDTO(BaseModel):
    email: str
    password: str
    name: str = ''
    instrument: str = ''
    funcao: str = ''
    city: str = ''
    first_on: str = ''
    years_old: int = 0
    avatar_url: str = ''
    biotext: str = ''
    description: str = ''
    ins: list[str] = Field(default_factory=list)
    social_link: str = ''

class UserOutDTO(BaseModel):
    id: UUID
    email: str
    password: str
    name: str
    instrument: str
    funcao: str
    city: str
    first_on: str
    years_old: int
    avatar_url: str
    biotext: str
    description: str
    ins: list[str]
    social_link: str
    created_at: datetime

    @classmethod
    def from_domain(cls, entity):
        return cls(
            id=entity.id,
            email=entity.email,
            name=entity.name,
            instrument=entity.instrument,
            funcao=entity.funcao,
            city=entity.city,
            first_on=entity.first_on,
            years_old=entity.years_old,
            avatar_url=entity.avatar_url,
            biotext=entity.biotext,
            description=entity.description,
            ins=entity.ins,
            social_link=entity.social_link,
            password=entity.password,
            created_at=entity.created_at
        )

class UserUpdateDTO(BaseModel):
    email: Optional[str] = None
    password: Optional[str] = None
    name: Optional[str] = None
    instrument: Optional[str] = None
    funcao: Optional[str] = None
    city: Optional[str] = None
    first_on: Optional[str] = None
    years_old: Optional[int] = None
    avatar_url: Optional[str] = None
    biotext: Optional[str] = None
    description: Optional[str] = None
    ins: Optional[list[str]] = None
    social_link: Optional[str] = None

class LoginInDTO(BaseModel):
    email: str
    password: str

class LoginOutDTO(BaseModel):
    access_token: str
    refresh_token: str

class RefreshTokenOutDTO(BaseModel):
    access_token: str