from pydantic import BaseModel
from typing import Optional
from typing import List
# class Blog(BaseModel):
#     title: str
#     body: str

# This schema we are using for to display only those details to user which we wants.
# class ShowBlog(Blog):
#     class Config():
#         orm_mode = True
# after this we will pass this schema into the response_model parameter within decorators.

# either you can write the schema like this:
class Blog(BaseModel):
    title: str
    body: str




class UserSchema(BaseModel):
    name: str
    email_addr: str
    password: str

class UserResponse(BaseModel):
    name: str
    email_addr: str
    blogs: List[Blog] = []

    class Config:
        from_attributes = True


class ShowBlog(BaseModel):
    title: str
    body: str
    creator: Optional[UserResponse] = None
    class Config():
        from_attributes = True

class Login(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email_addr: Optional[str] = None