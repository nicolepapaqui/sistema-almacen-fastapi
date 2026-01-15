from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from database import get_session

from models.rol import Rol
from database_test import rols_db
from controllers import rol_controller

router = APIRouter(prefix="/rols",
                   tags = ["rols"])

# -> list
@router.get("/") 
async def rols(db: Session = Depends(get_session)):
    return rol_controller.get_all_rols(db)

@router.get("/{id}")
async def search_rol(id: int, db: Session = Depends(get_session)):
    return rol_controller.search_rol(id, db)

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_rol(new_rol: Rol, db: Session= Depends(get_session)):
    return rol_controller.create_rol(new_rol,db)

@router.patch("/{id}", status_code=status.HTTP_200_OK)
async def update_rol(id: int, rol: Rol, db: Session= Depends(get_session)):
    return rol_controller.update_rol(id, rol, db)



