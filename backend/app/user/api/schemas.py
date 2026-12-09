from ninja import Schema
from pydantic import Field
from app.user.application.dtos import UserInDTO, LoginInDTO, UserUpdateDTO
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserIn(Schema):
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

    def to_dto(self) -> UserInDTO:
        return UserInDTO(
            email=self.email,
            name=self.name,
            instrument=self.instrument,
            funcao=self.funcao,
            city=self.city,
            first_on=self.first_on,
            years_old=self.years_old,
            avatar_url=self.avatar_url,
            biotext=self.biotext,
            description=self.description,
            ins=self.ins,
            social_link=self.social_link,
            password=self.password
        )

class UserOut(Schema):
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

    @staticmethod
    def from_domain(entity):
        return UserOut(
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

class PublicUserOut(Schema):
    id: UUID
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

    @staticmethod
    def from_domain(entity):
        return PublicUserOut(
            id=entity.id,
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
            social_link=entity.social_link
        )

class UserUpdate(Schema):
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

    def to_dto(self):
        return UserUpdateDTO(
            email=self.email,
            name=self.name,
            instrument=self.instrument,
            funcao=self.funcao,
            city=self.city,
            first_on=self.first_on,
            years_old=self.years_old,
            avatar_url=self.avatar_url,
            biotext=self.biotext,
            description=self.description,
            ins=self.ins,
            social_link=self.social_link,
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