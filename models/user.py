from pydantic import EmailStr
from sqlmodel import Field, SQLModel

class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True, description= "Primary key of user")
    id_rol: int | None = Field(default=None, foreign_key="rol.id", index= True, description= "Foreign key: Relationship with the rol")
    name: str = Field(index=True)
    email: EmailStr = Field(index=True, unique=True, max_length=100)
    is_active : bool = Field(default=True)


class UserDB(User):
    password: str
    
