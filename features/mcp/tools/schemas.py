from pydantic import BaseModel, Field


class ContactProp(BaseModel):
    name: str | None = Field(None, description="이름")
    email: str | None = Field(None, description="이메일 주소")


class ContactUser(BaseModel):
    name: str = Field(description="이름")
    email: str = Field(description="이메일 주소")
