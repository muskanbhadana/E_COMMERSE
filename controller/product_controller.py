    
    # from fastapi import FastAPI, Query
from sqlalchemy.orm import Session
from database import SessionLocal

from sqlalchemy.orm import Session
from fastapi import HTTPException
from model.product_model import Product
from schema.product_schema import ProductA,ProductUpdate
# ,Search_product,Product_Get, ProductUpdate
from model.category_model import Category
from model.manufacturer_model import Manufacturer
####################################################################################################
# Create_Product-----------------1
####################################################################################################
def create_product( product_in:ProductA,db:Session):
    manufacturer_product=db.query(Manufacturer).filter(Manufacturer.id==product_in.manufacturer_id).first()
    if not manufacturer_product:
         raise HTTPException(status_code=400,detail="not valid manufacturer_id")
    product_create=db.query(Product).filter(Product.product_name==product_in.product_name).first()
    if  product_create:
        raise HTTPException(status_code=404,detail="not vlaid product_name")
    
    discount=((product_in.MRP - product_in.selling_price) / product_in.MRP) * 100 
    new_product=Product(
        product_name=product_in.product_name,
        selling_price=product_in.selling_price,
        MRP=product_in.MRP,
        discount=discount,
        stock_quantity=product_in.stock_quantity,
        manufacturer_id=product_in.manufacturer_id
        
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    for brand_name in product_in.brand:
        brand_name=db.query(Category).filter(Category.brand==product_in.brand).first()
        if not brand_name:
            brand_name=Category(
                brand=product_in.brand,
                gender=product_in.gender
            )
            db.add(brand_name)
            db.commit()
            db.refresh(brand_name)
        new_product.categories.append(brand_name)
    
    db.commit()
    db.refresh(new_product)
    return new_product
    




# ###############################################
# get product by id------------------
# #####################################################
def get_product_by_manufacturer(manufacturer_id:int,db:Session):
    product_get=db.query(Product).filter(Product.manufacturer_id==manufacturer_id).first()
    if not product_get:
        raise HTTPException(status_code=404,detail="not valid product manufacturer_id")
    return product_get

####################################################
# Product--Update-------------
# ################################################
def product_update_by_manufacturer(id: int, data: ProductUpdate, db: Session):
    update_product = db.query(Product).filter(Product.manufacturer_id == id).first()
    if not update_product:
        raise HTTPException(status_code=404, detail="not valid update_product")
    dataupdate = data.dict(exclude_unset=True) 
    for key, value in dataupdate.items():
        setattr(update_product, key, value)  
    db.commit()
    db.refresh(update_product)  
    return {
        "message": "data updated successfully",
        "updated_product": update_product
    }

####################################################################################################
# Get all product-------------
####################################################################################################
####################################################################################################
from schema.product_schema  import ProductSearch
def search_products_controller(filters: ProductSearch, db: Session):
    query = db.query(Product)

    if filters.product_id:
        query = query.filter(Product.id == filters.product_id)

    if filters.product_name:
        query = query.filter(Product.product_name.ilike(f"%{filters.product_name}%"))

    return query.all()



from sqlalchemy import asc, desc
from sqlalchemy.orm import Session
from model.product_model import Product
from fastapi import HTTPException

###################################################
#  acs or desc
# #################################################
def get_by_order_controller(order_by: str, order_type: str, db: Session):
    query=db.query(Product)
    if order_by== "name":
        if order_type == "asc":
              ordered = query.order_by(asc(Product.product_name))
        else:
            ordered = query.order_by(asc(Product.product_name))
    else:
        if order_by== "id":
            if  order_type== "desc":
                 ordered = query.order_by(desc(Product.id))
        else:
                ordered = query.order_by(asc(Product.id))
    users=ordered.all()
    return users


def delete_product(id: int, db: Session):
    product_delete = db.query(Product).filter(Product.id == id).first()
    
    if not product_delete:
        raise HTTPException(status_code=404, detail="Product ID not valid")
    
    db.delete(product_delete)
    db.commit()

    return {"message": "Product deleted successfully"}




