from pydantic import BaseModel

class UserBase(BaseModel):
    name: str
    age: int

class User(UserBase):
    id: int
    class Config:
        orm_mode = True

class UserAdd(UserBase):
    description: str
    class Config:
        orm_mode = True

class UserCreate(UserBase):
    pass

class PostBase(BaseModel):
    author_id: int
    title: str
    body: str

class Post(PostBase):
    id: int
    author: User
    class Config:
        orm_mode = True

class PostCreate(PostBase):
    pass

class PostEdit(Post):
    pass


