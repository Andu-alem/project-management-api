from fastapi import APIRouter, Depends, FastAPI
from models import NewUser, UserModel, UserRegisterResponse, UserLoginResponse

def get_router(app: FastAPI) -> APIRouter:
    router = APIRouter(
        prefix="/auth", 
        tags=["auth"]
    )

    @router.post("/register", response_model=UserRegisterResponse)
    async def register_user(user: NewUser):
        return await app.users.create_user(user)

    @router.post("/login", response_model=UserLoginResponse)
    async def login_user(user: NewUser):
        return await app.users.login_user(user)

    @router.post("/refresh-token")
    async def refresh_token(token: str):
        return await app.users.refresh_access_token(token)

    return router
