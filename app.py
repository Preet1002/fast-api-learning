from fastapi import Depends,FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import product
from database import Session, engine
import database_models
from sqlalchemy.orm import session
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def index():
    return "Hello, World!" 
def get_db():
    db=Session()
    try:
        yield db
    finally:
        db.close()

products=[
    product(id=1, name="Laptop", description="A high-performance laptop", price=1200, quantity=10),
    product(id=2, name="Smartphone", description="A latest model smartphone", price=800, quantity=20),
    product(id=3, name="Headphones", description="Noise-cancelling headphones", price=200, quantity=15)
]

@app.get("/products")
def get_products(db: session= Depends(get_db)):
    db_products=db.query(database_models.product).all() 
    return db_products

def init_db():
    db=Session()
    count=db.query(database_models.product).count()
    if count==0:
        for p in products:
            db.add(database_models.product(**p.model_dump()))
    db.commit()
init_db()

@app.get("/products/{id}")
def get_product(id: int,db: session= Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        return db_product
    return "Product not found"
@app.post("/products")
def add_product(Product: product,db: session= Depends(get_db)):
    db.add(database_models.product(**Product.model_dump()))
    db.commit()
    return Product
@app.put("/products/{id}")
def update_product(id: int, Product: product,db: session= Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        db_product.name=Product.name
        db_product.description=Product.description
        db_product.price=Product.price
        db_product.quantity=Product.quantity
        db.commit()
        return "Product updated successfully" 
    else:
        return "Product not found"

@app.delete("/products/{id}")
def delete_product(id: int,db: session= Depends(get_db)):
    db_product=db.query(database_models.product).filter(database_models.product.id==id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product deleted successfully"
    else:
         return "Product not found"