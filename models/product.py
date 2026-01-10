from sqlmodel import Field, SQLModel
from enum import Enum

class StateProduct(str, Enum):
    ACTIVO = "active"
    INACTIVO = "disabled"
    AGOTADO = "out_of_stock"

class CategorieProduct(str, Enum):
    TABLEROS = "boards"
    PLC = "plc"
    ELECTRICIDAD = "electricity"
    CONTROL = "control" 
    HMI = "hmi"
    SENSORES = "sensors"
    ACCESORIOS = "accessories"
    CABLEADO_Y_CONECTIVIDAD = "cabling" 
    SEGURIDAD = "security"
    REFACCIONES = "spare_parts"


class Product(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key= True, description="Primary key of product")
    name: str | None = Field(index=True, description="Product name")
    description : str | None = Field(default=None, max_length=100, description="Description of the prodcut")
    code : str | None = Field(default= None)
    category : CategorieProduct = Field(index=True, description="Product category")
    amount : int = Field(gt= 0, description= "Amount of products to enter or leave")
    price : int | None = Field(gt = 0, description= "Price of the product per piece, box or package")
    state : StateProduct = Field(default= "active", index=True, description="State of product in this moment")


