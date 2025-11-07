from pydantic import BaseModel
from fastapi_users import schemas
import uuid

class PosCreate(BaseModel):
    title: str
    content: str

class PostResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    caption: str
    url: str
    file_type: str
    file_name: str

    class Config:
        orm_mode = True

class UserRead(schemas.BaseUser[uuid.UUID]):
    pass

class UserCreate(schemas.BaseUserCreate):
    pass

class UserUpdate(schemas.BaseUserUpdate):
    pass