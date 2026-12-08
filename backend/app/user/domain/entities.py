from dataclasses import dataclass, field
from uuid import UUID, uuid4
from datetime import datetime

@dataclass
class UserEntity:
    id: UUID | None = field(default_factory=uuid4)
    email: str = field(default='')
    password: str = field(default='')
    name: str = field(default='')
    instrument: str = field(default='')
    funcao: str = field(default='')
    city: str = field(default='')
    first_on: str = field(default='')
    years_old: int = field(default=0)
    avatar_url: str = field(default='')
    biotext: str = field(default='')
    description: str = field(default='')
    ins: list[str] = field(default_factory=list)
    social_link: str = field(default='')
    created_at: datetime = field(default_factory=datetime.now)

    def change_email(self, email: str):
        if email:
            self.email = email

    def change_password(self, password: str):
        if password:
            self.password = password

    def update_profile(
        self,
        name: str | None = None,
        instrument: str | None = None,
        funcao: str | None = None,
        city: str | None = None,
        first_on: str | None = None,
        years_old: int | None = None,
        avatar_url: str | None = None,
        biotext: str | None = None,
        description: str | None = None,
        ins: list[str] | None = None,
        social_link: str | None = None,
    ):
        if name is not None:
            self.name = name
        if instrument is not None:
            self.instrument = instrument
        if funcao is not None:
            self.funcao = funcao
        if city is not None:
            self.city = city
        if first_on is not None:
            self.first_on = first_on
        if years_old is not None:
            self.years_old = years_old
        if avatar_url is not None:
            self.avatar_url = avatar_url
        if biotext is not None:
            self.biotext = biotext
        if description is not None:
            self.description = description
        if ins is not None:
            self.ins = ins
        if social_link is not None:
            self.social_link = social_link

@dataclass
class RefreshTokenEntity:
    id: UUID | None = field(default_factory=uuid4)
    token: str = field(default='')
    user: UUID | None = field(default=None)
    active: bool = field(default=True)
    created_at: datetime = field(default_factory=datetime.now)

    def change_active(self, active: bool):
        if type(active) == bool:
            self.active = active