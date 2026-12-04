from pydantic import BaseModel, Field


class UserSearch(BaseModel):
    name: str | None = Field(None, description="검색에 사용할 연락처에 등록된 이름")
    email: str | None = Field(
        None, description="검색에 사용할 연락처에 등록된 이메일 주소"
    )


class UserSync(BaseModel):
    name: str = Field(description="연락처에 등록할 이름")
    email: str = Field(description="연락처에 등록할 이메일 주소")


class UserResponse(BaseModel):
    id: str = Field(description="연락처 고유값")
    name: str = Field(description="연락처에 등록된 이름")
    email: str = Field(description="연락처에 등록된 이메일 주소")
