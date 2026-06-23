from app.auth.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate
from app.auth.jwt import create_access_token
from app.auth.security import (
    hash_password,
    verify_password,
)



class AuthService:

    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def register(self, payload: UserCreate):

        existing_user = await self.repo.get_by_email(
            payload.email
        )

        if existing_user:
            raise ValueError(
                "Email already exists"
            )

        user = User(
            email=payload.email,
            hashed_password=hash_password(
                payload.password
            ),
            full_name=payload.full_name,
        )

        return await self.repo.create(user)
    async def login(
        self,
        email: str,
        password: str,
        ):

        user = await self.repo.get_by_email(email)

        if not user:
            raise ValueError(
            "Invalid credentials"
            )

        if not verify_password(
            password,
            user.hashed_password,
        ):
            raise ValueError(
            "Invalid credentials"
        )

        token = create_access_token(
        str(user.id)
    )

        return token