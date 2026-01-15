from fastapi import HTTPException, status
from sqlmodel import Session, select

from models.rol import Rol, RolUpdate

def get_all_rols(db: Session):
    try:
        return db.exec(select(Rol)).all()
    except: 
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail="There are no rols yet")

def search_rol(id: int, db: Session):
    try:
        query = select(Rol).where(Rol.id == id)
        data = db.exec(query).first()
        if data == None:
            raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail= "Rol does not exist")
        return data

    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail= "Wrong input")

def create_rol(new_rol: Rol, db: Session):
    try: 
        query = select(Rol).where(Rol.id == new_rol.id)
        data = db.exec(query).first()

        if data == None:
            db.add(new_rol)
            db.commit()
            db.refresh(new_rol)
            return new_rol
        else:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Rol already exist")
    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Wrong input")
    
def update_rol(id: int, rol: RolUpdate, db: Session):
    try:
        rol_in_db = db.get(Rol, id)

        if not rol_in_db:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Rol doesnt exist")
        
        data = rol.model_dump(exclude_unset=True)
        rol_in_db.sqlmodel_update(data)
        db.add(rol_in_db)
        db.commit()
        db.refresh(rol_in_db)

        return {"message": "Rol succesfully updated", 
                "data": rol_in_db}

    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Wrong input")
