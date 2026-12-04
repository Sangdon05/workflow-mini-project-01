from typing import Annotated

from fastapi import APIRouter, Depends

from shared.core.database import AsyncSession, get_db

from .repositories import UserRepository
from .service import UserService


def create_user_repository(
    session: Annotated[AsyncSession, Depends(get_db)],
) -> UserRepository:
    return UserRepository(session)


def create_user_service(
    session: Annotated[AsyncSession, Depends(get_db)],
    repository: Annotated[UserRepository, Depends(create_user_repository)],
) -> UserService:
    return UserService(
        session=session,
        repository=repository,
    )


router = APIRouter(prefix="/v1/contacts")
service = Annotated[UserService, Depends(create_user_service)]


@router.get("search", tags=["주소록"], summary="주소록 조회")
async def search(name: str | None, email: str | None):
    return {}


@router.post("sync", tags=["주소록"], summary="주소록 동기화")
async def sync(name: str, email: str):
    return {}
