from sqlmodel import Field, SQLModel

class Rol(SQLModel, table=True):
    id : int | None = Field(default=None, primary_key = True, description= "Primary key of rol")
    name : str = Field(index=True, max_length= 150)
    namecode: str = Field(index=True, max_length=50)
    description : str | None = Field(default=None, max_length=100, description="Description of the rol type")

class RolUpdate(Rol, table=True):
    name : str | None = None
    namecode: str | None = None
    description : str | None = None

