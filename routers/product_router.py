from fastapi import APIRouter, HTTPException, status
from models.product import Product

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


router = APIRouter(prefix=("/products"),
                   tags = ["products"],
                   responses={404: {"message": "Not found"}})


@router.get("/")
async def products():
    return products_db

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_product(product : Product) -> Product:
    if product in products_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product already exist")
    products_db.append(product)
    return product

@router.put("/", status_code=status.HTTP_200_OK) #No debería poderse actualizar el amount, solo sumarse o restarse
async def update_products(product: Product):

    found = False
    for index, current_product in enumerate(products_db):
        if current_product.id == product.id:
            products_db[index] = product
            found = True
            return {"message": "Product successfully updated"}
    
    if not found:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product not found")
        
