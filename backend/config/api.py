from ninja import NinjaAPI
from app.user.api.views import user_router, auth_router

app = NinjaAPI(
    title='Metamorfose WEB APPLICATION',
    description='API da web aplicação da banda Metamorfose',
    docs_url='/docs/'
)

app.add_router('/auth', auth_router, tags=['Auth'])
app.add_router('/user', user_router, tags=['User'])