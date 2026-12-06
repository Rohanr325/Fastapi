from fastapi import FastAPI
from models import Product
app = FastAPI()

@app.get("/")
def greet():
   return "Welcome to the website"

products =[
    Product(id =1,name ="Phone",description ="Budget phone",price =99,quantity =10),
    Product(id =2,name ="Pe",description =" phone",price =9,quantity = 1)
]


@app.get("/products")
def get_all_products():
   return products


@app.get("/product/{id}")
def get_products_by_id(id:int):
   for product in products:
      if product.id == id:
         return product
   return "Product Not found"


@app.post("/product")
def add_product(product: Product):
   products.append(product)
   return product

@app.delete("/product")
def delete_product(id:int):
   for i in range(len(products)):
      if products[i].id == id:
         del products[i]
         return "Deleted"
   return "Product not found"

@app.put("/product")
def update_product(id:int,product:Product):  
   for i in range(len(products)):
      if products[i].id == id:
         products[i]= product
         return "Product updated successfully"
   return "Product not found"   