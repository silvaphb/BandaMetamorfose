from uuid import UUID
from app.user.domain.entities import RefreshTokenEntity, UserEntity
from app.user.domain.repositories import IUserRepository, IRefreshTokenRepository
from app.user.infrastructure.models import User, RefreshToken
from typing import List

class UserRepository(IUserRepository):
    def save(self, user: UserEntity) -> UserEntity:
        User.objects.update_or_create(
            id=user.id,
            defaults={
                'email': user.email,
                'password': user.password,
                'name': user.name,
                'instrument': user.instrument,
                'funcao': user.funcao,
                'city': user.city,
                'first_on': user.first_on,
                'years_old': user.years_old,
                'avatar_url': user.avatar_url,
                'biotext': user.biotext,
                'description': user.description,
                'ins': user.ins,
                'social_link': user.social_link,
                'created_at': user.created_at
            }
        )
        return user

    def find_by_id(self, id: UUID) -> UserEntity | None:
        try:
            return self.to_entity(User.objects.get(id=id))
        except User.DoesNotExist:
            return None

    def find_by_email(self, email: str) -> UserEntity | None:
        try:
            return self.to_entity(User.objects.get(email=email))
        except User.DoesNotExist:
            return None

    def find_by_name(self, name: str) -> UserEntity | None:
        try:
            return self.to_entity(User.objects.filter(name=name).first())
        except User.DoesNotExist:
            raise None

    def list_all(self) -> List[UserEntity]:
        return [self.to_entity(user) for user in User.objects.all()]

    def verify_by_email(self, email: str) -> bool:
        return User.objects.filter(email=email).exists()

    def to_entity(self, model) -> UserEntity:
        return UserEntity(
            id=model.id,
            email=model.email,
            name=model.name,
            instrument=model.instrument,
            funcao=model.funcao,
            city=model.city,
            first_on=model.first_on,
            years_old=model.years_old,
            avatar_url=model.avatar_url,
            biotext=model.biotext,
            description=model.description,
            ins=model.ins,
            social_link=model.social_link,
            password=model.password,
            created_at=model.created_at
        )

class RefreshTokenRepository(IRefreshTokenRepository):
    def save(self, refresh_token: RefreshTokenEntity) -> RefreshTokenEntity:
        RefreshToken.objects.update_or_create(
            id=refresh_token.id,
            defaults={
                'token': refresh_token.token,
                'user_id': refresh_token.user,
                'active': refresh_token.active,
                'created_at': refresh_token.created_at
            }
        )
        return refresh_token

    def find_by_id(self, id: UUID) -> RefreshTokenEntity | None:
        try:
            return self.to_entity(RefreshToken.objects.get(id=id))
        except RefreshToken.DoesNotExist:
            return None

    def list_from_user_id(self, user_id: UUID) -> List[RefreshTokenEntity] | None:
        try:
            return [self.to_entity(refresh_token) for refresh_token in RefreshToken.objects.filter(user=user_id)]
        except RefreshToken.DoesNotExist:
            return None

    def verify_by_user(self, user_id: UUID) -> bool:
        return RefreshToken.objects.filter(user=user_id).exists()

    def verify_active(self, user_id: UUID) -> bool:
        return RefreshToken.objects.get(user=user_id).active

    def delete_by_user_id(self, user_id: UUID) -> None:
        RefreshToken.objects.get(user=user_id).delete()
        return None

    def to_entity(self, model):
        return RefreshTokenEntity(
            id=model.id,
            token=model.token,
            user=model.user,
            active=model.active,
            created_at=model.created_at
        )