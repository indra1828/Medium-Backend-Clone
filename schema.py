from pydantic import BaseModel, EmailStr
import uuid

class UserCreate(BaseModel):
    username: str
    email: EmailStr  
    password: str

class UserResponse(BaseModel):
    id: uuid.UUID
    username: str
    email: EmailStr

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None