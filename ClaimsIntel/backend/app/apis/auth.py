import secrets

from fastapi import APIRouter
from pydantic import BaseModel

from app.seed.claims_seed import MOCK_USERS
from app.storage.db import TOKENS
from app.utils.errors import AppError

router = APIRouter(tags=["auth"])


class Login(BaseModel):
    username: str
    password: str


@router.post("/auth/login")
def login(body: Login):
    user = MOCK_USERS.get(body.username)
    if not user or user["password"] != body.password:
        raise AppError("auth.invalid", "invalid credentials", 401)
    token = secrets.token_urlsafe(16)  # mock token, not a real JWT
    TOKENS[token] = body.username
    return {"token": token, "role": user["role"]}
