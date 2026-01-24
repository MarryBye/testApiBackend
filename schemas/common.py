from datetime import date

from pydantic import BaseModel, Field

from enums.common import Gender

class AuthUserSchema(BaseModel):
    login: str = Field(..., alias="login")
    password: str = Field(..., alias="password")

class BaseUserSchema(BaseModel):
    username: str = Field(..., alias="username")

    first_name: str = Field(..., alias="first_name")
    last_name: str = Field(..., alias="last_name")
    date_of_birth: date = Field(..., alias="date_of_birth")
    gender: Gender = Field(..., alias="gender")

    phone: str = Field(..., alias="phone")

class UserSchema(BaseUserSchema):
    id: int = Field(..., alias="id")
    created_at: date = Field(..., alias="created_at")
    changed_at: date = Field(..., alias="changed_at")

class CreateUserSchema(BaseUserSchema):
    pass

class UpdateUserSchema(BaseUserSchema):
    pass