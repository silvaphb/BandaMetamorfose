from dependency_injector import providers, containers
from app.user.infrastructure.repository import UserRepository, RefreshTokenRepository
from app.user.infrastructure.service import CryptoHashService, TokenService
from app.user.application.use_cases import RegisterUserUseCase, ReturnWithIdUserUseCase, ReturnAllUserUseCase, ReturnWithNameUserUseCase, UpdateUserUseCase, LoginUserUseCase, RefreshTokenMakeAccessUseCase

class UserContainer(containers.DeclarativeContainer):
    user_repo = providers.Factory(UserRepository)
    cryptohash_service = providers.Factory(CryptoHashService)

    register_use_case = providers.Factory(
        RegisterUserUseCase,
        user_repo = user_repo, cryptohash_service = cryptohash_service
    )

    return_with_id_use_case = providers.Factory(
        ReturnWithIdUserUseCase,
        user_repo = user_repo
    )

    return_with_name_use_case = providers.Factory(
        ReturnWithNameUserUseCase,
        user_repo = user_repo
    )

    return_all_use_case = providers.Factory(
            ReturnAllUserUseCase,
            user_repo = user_repo
    )

    update_use_case = providers.Factory(
        UpdateUserUseCase,
        user_repo = user_repo, cryptohash_service = cryptohash_service
    )

class AuthContainer(containers.DeclarativeContainer):
    user_repo = providers.Factory(UserRepository)
    cryptohash_service = providers.Factory(CryptoHashService)
    token_service = providers.Factory(TokenService)
    refresh_repo = providers.Factory(RefreshTokenRepository)

    login_use_case = providers.Factory(
        LoginUserUseCase,
        user_repo = user_repo,
        cryptohash_service = cryptohash_service,
        token_service = token_service,
        refresh_repo = refresh_repo
    )

    refresh_use_case = providers.Factory(
        RefreshTokenMakeAccessUseCase,
        user_repo = user_repo,
        token_service = token_service,
        refresh_repo = refresh_repo
    )
