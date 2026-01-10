from fastapi import APIRouter, HTTPException, status
from models.rol import Rol

rols_db = [
    Rol(id= 0,name="Administrador", namecode="admin", description="General system admin"),
    Rol(id= 1, name="Responsable de almacén", namecode="warehouse_manager", description="Responsible for monitoring movements in the warehouse"),
    Rol(id= 2,name="Usuario", namecode="user", description="This user can consult about products in the warehouse")
]

router = APIRouter(prefix="/rols",
                   tags = ["rols"])

@router.get("/") 
async def rols() -> list:
    return rols_db

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_rol(rol : Rol)-> Rol:
    if rol in rols_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Rol already exist")
    rols_db.append(rol)
    return rol

@router.put("/", status_code=status.HTTP_200_OK)
async def update_rol(rol: Rol):

    for index, current_rol in enumerate(rols_db):
        if current_rol.id == rol.id:
            rols_db[index] = rol
            fount = True
            return "Rol succesfully updated"
    
    if not fount:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Rol not found")
    


