from ninja import Router
from uuid import UUID
from django.db.transaction import atomic
from app.user.api.auth import Authentication
from app.user.api.dependencies import AuthContainer, UserContainer
from app.user.api.schemas import LoginIn, LoginOut, UserIn, UserOut, UserUpdate, RefreshTokenOut, PublicUserOut
from app.user.domain.exceptions import NotFoundUserException
from typing import Optional, List

auth_router = Router()
user_router = Router()

auth_container = AuthContainer()
user_container = UserContainer()

@auth_router.post('/login', response={200: LoginOut})
@atomic
def login(request, data: LoginIn):
    use_case = auth_container.login_use_case()

    dto = data.to_dto()

    response = use_case.execute(dto)

    return 200, LoginOut.from_domain(response)

@auth_router.get('/refresh', response={200: RefreshTokenOut})
def refresh(request, refresh_token: str):
    use_case = auth_container.refresh_use_case()

    response = use_case.execute(refresh_token)

    return 200, RefreshTokenOut.from_domain(response)

@user_router.post('/register', response={201: UserOut})
@atomic
def register_user(request, data: UserIn):
    use_case = user_container.register_use_case()

    dto = data.to_dto()

    response = use_case.execute(dto)

    return 201, UserOut.from_domain(response)

@user_router.patch('/update', response={200: UserOut}, auth=Authentication())
@atomic
def update_user(request, data: Optional[UserUpdate] = None):
    use_case = user_container.update_use_case()

    dto = data.to_dto()

    response = use_case.execute(request.auth.id, dto)

    return 200, UserOut.from_domain(response)

@user_router.get('/my_info', response={200: UserOut}, auth=Authentication())
def me(request):
    use_case = user_container.return_with_id_use_case()

    response = use_case.execute(request.auth.id)

    return 200, UserOut.from_domain(response)

@user_router.get('/by_name', response={200: PublicUserOut, 404: dict})
def by_name(request, name: str):
    use_case = user_container.return_with_name_use_case()

    try:
        response = use_case.execute(name)
    except NotFoundUserException:
        return 404, {'detail': 'Integrante não encontrado'}

    return 200, PublicUserOut.from_domain(response)

@user_router.get('/all', response={200: List[PublicUserOut]})
def all_users(request):
    use_case = user_container.return_all_use_case()

    responses = use_case.execute()

    return 200, [PublicUserOut.from_domain(response) for response in responses]

@user_router.get('/{id}', response={200: PublicUserOut})
def find_user(request, id: UUID):
    use_case = user_container.return_with_id_use_case()

    response = use_case.execute(id)

    return 200, PublicUserOut.from_domain(response)