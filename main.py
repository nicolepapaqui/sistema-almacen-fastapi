from fastapi import FastAPI
from sqlmodel import SQLModel
from database import engine
from routers import product_log_router, product_router, rol_router, user_router

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(user_router.router)
app.include_router(rol_router.router)
app.include_router(product_router.router)
app.include_router(product_log_router.router)


