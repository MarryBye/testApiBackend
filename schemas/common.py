from pydantic import BaseModel, Field


class BaseUserSchema(BaseModel):
    login: str = Field(..., alias="login")
    password: str = Field(..., alias="password")
    email: str = Field(..., alias="email")
    first_name: str = Field(..., alias="first_name")
    last_name: str = Field(..., alias="last_name")
    age: int = Field(..., alias="age")
    gender: str = Field(..., alias="gender")

class UserSchema(BaseUserSchema):
    id: int = Field(..., alias="id")

class CreateUserSchema(BaseUserSchema):
    pass

class UpdateUserSchema(BaseModel):
    age: int = Field(..., alias="age")