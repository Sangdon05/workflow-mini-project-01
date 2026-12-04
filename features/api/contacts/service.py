from sqlalchemy.ext.asyncio import AsyncSession

from features.api.contacts.models import User

from .repositories import UserRepository
from .schemas import UserResponse, UserSync


class UserService:
    def __init__(
        self,
        session: AsyncSession,
        repository: UserRepository,
    ) -> None:
        self.session = session
        self.repository = repository

    def _convert_to_entity(self, store: User) -> UserResponse:
        return UserResponse(
            id=str(store.id),
            name=store.name,
            email=store.email,
        )

    async def search(self, name: str | None, email: str | None) -> list[UserResponse]:
        if email:
            model = await self.repository.search_by_email(email)
            if model:
                return [self._convert_to_entity(model)]
            else:
                return []
        elif name:
            models = await self.repository.search_by_name(name)
            return [self._convert_to_entity(model) for model in models]
        else:
            return []

    async def sync(self, name: str, email: str) -> UserResponse:
        user = UserSync(name=name, email=email)
        model = await self.repository.sync(user)
        await self.session.commit()
        await self.session.flush()
        return self._convert_to_entity(model)
