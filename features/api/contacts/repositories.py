from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import User
from .schemas import UserSync


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def search_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        return (await self.session.execute(stmt)).scalar_one_or_none()

    async def search_by_name(self, name: str) -> list[User]:
        stmt = select(User).where(User.name == name)
        models = (await self.session.execute(stmt)).scalars().all()
        return list(models)

    async def sync(self, user: UserSync) -> User:
        value = User(name=user.name, email=user.name)
        return value
