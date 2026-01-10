from sqlmodel import Field, SQLModel
from enum import Enum

class Movement(str, Enum):
    INGRESO = "enter"
    SALIDA = "leave"

class ProductLog(SQLModel, table=True):
    id : int | None = Field(default=None, primary_key= True, description = "Primary key of log")
    id_product : int = Field(foreign_key="product.id", index= True, description= "Foreign key: Relationship with the product")
    id_user : int = Field(index= True, foreign_key= "user.id", description= "Foreing key: Relationship with the user")
    movement : Movement = Field(description="Entry or exit product")

