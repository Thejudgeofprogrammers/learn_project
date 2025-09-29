from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    id: int
    username: str
    email: EmailStr
    password: str

class UserRequestCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserRequestUpdate(BaseModel):
    username: str | None = None
    email: EmailStr | None = None

class UserRequestRemove(BaseModel):
    id: int

class UserResponseCreate(BaseModel):
    id: int
    
    class Config:
        orm_mode = True

class UserResponseUpdate(BaseModel):
    id: int
    
    class Config:
        orm_mode = True

class UserResponseRemove(BaseModel):
    id: int
    message: str = "User successfully removed"
    
    class Config:
        orm_mode = True