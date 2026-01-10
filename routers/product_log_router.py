from fastapi import APIRouter, HTTPException, status
from models.product_log import ProductLog
from database_test import logs_db

router= APIRouter(prefix="/logs", 
                  tags=["logs"])

@router.get('/')
async def logs():
    if not logs_db:
        return {"message" : "There are no logs yet"}
    return logs_db

@router.post('/')
async def create_log(log: ProductLog):
    try:
        logs_db.append(log)
        return {"message": "Los succesfully created"}
    except:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Wrong input data")
    


