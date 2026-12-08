from dataclasses import dataclass, field
from uuid import UUID, uuid4
from datetime import datetime

@dataclass
class UserEntity:
    id: UUID | None = field(default_factory=uuid4)
    email: str = field(default='')
    password: str = field(default='')
    created_at: datetime = field(default_factory=datetime.now)

    def change_email(self, email: str):
        if email:
            self.email = email

    def change_password(self, password: str):
        if password:
            self.password = password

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