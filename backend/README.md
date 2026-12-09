# AuthAPI
![build: complete](https://www.freewebtools.com/api/badge/build-complete-4c1.svg?style=plastic&labelColor=555)
![type: study](https://www.freewebtools.com/api/badge/type-study-007ec6.svg?style=plastic&labelColor=555)

Aplicação feita para desenvolver metodos de desenvolvimento e estruturação de projetos em conjunto com o estudo de autenticação Bearer do Django Ninja.

# Endpoints
O backend permite chamadas CORS do site `https://mandametamorfose.vercel.app` e dos enderecos locais listados em `CORS_ALLOWED_ORIGINS`. Se o frontend usar outro dominio, configure essa variavel no ambiente do backend como uma lista de origens separadas por virgula.

## Auth
```/api/v1/auth/login``` - Realiza login com email e senha retornando access token e refresh token do acesso da conta.

```/api/v1/auth/refresh``` - Usa o refresh token para realizar a criação de um novo access token e retorna o mesmo.

## User
```/api/v1/user/register``` - Realiza registro do usuario no banco de dados com email e senha (Criptografada).

```api/v1/user/update``` - Realiza atualização na conta do usuario logado.

```api/v1/user/my_info``` - Retorna as informações da conta do usuario logado.

```api/v1/user/{id}``` - Usada por desenvolvedor para pegar informações de determinado usuario por ID.

# Tabelas
## User:
**ID:** Identificador unico por usuario.

**EMAIL:** Principal forma de cadastrar usuarios e realizar login.

**PASSWORD:** Senha que verifica se é o dono daquela conta (Criptografada).

**NAME:** Nome do usuario.

**INSTRUMENT:** Instrumento do usuario.

**FUNCAO:** Funcao do usuario na banda.

**CITY:** Cidade do usuario.

**FIRST_ON:** Data ou ano em que o usuario entrou na banda.

**YEARS_OLD:** Idade do usuario em anos.

**AVATAR_URL:** URL da imagem de perfil do usuario.

**BIOTEXT:** Texto curto de biografia do usuario.

**DESCRIPTION:** Descricao do usuario.

**INS:** Lista de strings com os perfis do usuario no Instagram.

**SOCIAL_LINK:** Link social do usuario.

**CREATED_AT:** Usado para desenvolvedores ou logs.

O container aplica as migrações ao iniciar. Em um banco existente que ainda nao possui historico de migracoes do Django, a migração inicial é reconhecida com `--fake-initial` e as migrações seguintes são aplicadas normalmente.
Se o deploy usar um comando de inicializacao personalizado, execute `python manage.py migrate --fake-initial --noinput` antes de iniciar o servidor.

## RefreshToken:
**ID:** Identificador unico por refresh token.

**TOKEN:** Guarda o refresh token referente a entidade.

**USER:** Referencia o usuario de posse desse refresh token.

**ACTIVE:** Status do refresh token usado para revogar determinado token caso necessario.

**CREATED_AT:** Usado para desenvolvedores ou logs.

## Topicos aprendidos:
- Estruturação de aplicações API
- Metodos de desenvolvimento hexagonal
- Autenticação Bearer do Django Ninja


__Primeira aplicação utilizando esse metodos__