from app.user.domain.repositories import IUserRepository, IRefreshTokenRepository
from app.user.application.dtos import UserInDTO, UserOutDTO, UserUpdateDTO, LoginInDTO, LoginOutDTO, RefreshTokenOutDTO
from app.user.domain.exceptions import UserAlreadyExistsException, NotFoundUserException, LoginInvalidFieldException, InvalidRefreshTokenException
from app.user.domain.servicies import ICryptoHashService, ITokenService
from app.user.domain.entities import UserEntity, RefreshTokenEntity
from uuid import UUID
from typing import List

class RegisterUserUseCase:
    def __init__(self, user_repo: IUserRepository, cryptohash_service: ICryptoHashService):
        self.user_repo = user_repo
        self.cryptohash_service = cryptohash_service

    def execute(self, dto: UserInDTO) -> UserOutDTO:
        if self.user_repo.verify_by_email(dto.email):
            raise UserAlreadyExistsException('already exists user with email')

        dto.password = self.cryptohash_service.hash(dto.password)

        entity = UserEntity(
            email=dto.email,
            name=dto.name,
            instrument=dto.instrument,
            funcao=dto.funcao,
            city=dto.city,
            first_on=dto.first_on,
            years_old=dto.years_old,
            avatar_url=dto.avatar_url,
            biotext=dto.biotext,
            description=dto.description,
            ins=dto.ins,
            social_link=dto.social_link,
            password=dto.password
        )

        entity = self.user_repo.save(entity)
        return UserOutDTO.from_domain(entity)

class ReturnWithIdUserUseCase:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    def execute(self, id: UUID) -> UserOutDTO:
        user = self.user_repo.find_by_id(id)
        if not user:
            raise NotFoundUserException('not found user with id')

        return UserOutDTO.from_domain(user)

class ReturnWithNameUserUseCase:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    def execute(self, name: str) -> UserOutDTO:
        user = self.user_repo.find_by_name(name)
        if not user:
            raise NotFoundUserException('not found user with name')

        return UserOutDTO.from_domain(user)

class ReturnAllUserUseCase:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    def execute(self) -> List[UserOutDTO]:

        return [UserOutDTO.from_domain(user) for user in self.user_repo.list_all()]

class UpdateUserUseCase:
    def __init__(self, user_repo: IUserRepository, cryptohash_service: ICryptoHashService):
        self.user_repo = user_repo
        self.cryptohash_service = cryptohash_service

    def execute(self, id: UUID, dto: UserUpdateDTO) -> UserOutDTO:
        entity = self.user_repo.find_by_id(id)
        if not entity:
            raise NotFoundUserException('not found user with id')

        if dto.email:
            entity.change_email(dto.email)

        if dto.password:
            dto.password = self.cryptohash_service.hash(dto.password)
            entity.change_password(dto.password)

        entity.update_profile(
            name=dto.name,
            instrument=dto.instrument,
            funcao=dto.funcao,
            city=dto.city,
            first_on=dto.first_on,
            years_old=dto.years_old,
            avatar_url=dto.avatar_url,
            biotext=dto.biotext,
            description=dto.description,
            ins=dto.ins,
            social_link=dto.social_link,
        )

        entity = self.user_repo.save(entity)
        return UserOutDTO.from_domain(entity)

class LoginUserUseCase:
    def __init__(self, user_repo: IUserRepository, cryptohash_service: ICryptoHashService, token_service: ITokenService, refresh_repo: IRefreshTokenRepository):
        self.user_repo = user_repo
        self.cryptohash_service = cryptohash_service
        self.token_service = token_service
        self.refresh_repo = refresh_repo

    def execute(self, dto: LoginInDTO) -> LoginOutDTO:
        user = self.user_repo.find_by_email(dto.email)
        if not user:
            raise NotFoundUserException('not found with this email')

        print(self.cryptohash_service.verify_hashes(dto.password, user.password))
        if not self.cryptohash_service.verify_hashes(dto.password, user.password):
            raise LoginInvalidFieldException('wrong password')

        access_token = self.token_service.generate_access_token(user)
        if self.refresh_repo.verify_by_user(user.id):
            self.refresh_repo.delete_by_user_id(user.id)

        refresh_token = self.token_service.generate_refresh_token(user)
        entity = RefreshTokenEntity(
            user=user.id,
            token=refresh_token,
            active=True
        )
        self.refresh_repo.save(entity)
        
        return LoginOutDTO(
            access_token=access_token,
            refresh_token=refresh_token
        )

class RefreshTokenMakeAccessUseCase:
    def __init__(self, user_repo: IUserRepository, token_service: ITokenService, refresh_repo: IRefreshTokenRepository):
        self.user_repo = user_repo
        self.token_service = token_service
        self.refresh_repo = refresh_repo

    def execute(self, refresh_token: str) -> RefreshTokenOutDTO:
        token_decoded = self.token_service.decode_token(refresh_token)
        if not self.refresh_repo.verify_active(token_decoded['sub']):
            raise InvalidRefreshTokenException('this token is not active')

        user = self.user_repo.find_by_id(token_decoded['sub'])
        if not user:
            raise NotFoundUserException('not found this user reference on refresh token')
        
        access_token = self.token_service.generate_access_token(user)
        return RefreshTokenOutDTO(access_token=access_token)