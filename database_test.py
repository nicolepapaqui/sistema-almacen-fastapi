from models.rol import Rol
from models.user import User
from models.product import Product


rols_db = [
    Rol(id= 0,name="Administrador", namecode="admin", description="General system admin"),
    Rol(id= 1, name="Responsable de almacén", namecode="warehouse_manager", description="Responsible for monitoring movements in the warehouse"),
    Rol(id= 2,name="Usuario", namecode="user", description="This user can consult about products in the warehouse")
]

users_db = [
    User(id=0, id_rol = 1, name = "Alma Montes", email="almamontes@gmail.com", is_active=True),
    User(id=1, id_rol = 2, name= "Genaro Cabrera", email="genarocabrera@gmail.com", is_active=True),
    User(id=2, id_rol = 1, name = "Diego Linares", email="diegolinares@gmail.com", is_active=True)
]

products_db= [
    Product(id=1,
            name= "Cable Test",
            description="Lorem Ipsum is simply dummy text of the printing and typesetting industry.",
            code= "DEF-def-5678",
            category="cabling",
            amount= 10,
            price = 2,
            state="active"),
    Product(id=2,
            name= "Sensor Test",
            description="Lorem Ipsum is simply dummy text of the printing and typesetting industry.",
            code= "ABC-abc-1234",
            category="sensors",
            amount= 3,
            price = 2,
            state = "active")
]

logs_db = [

]