# router/category_router.py
from fastapi import APIRouter,Depends
from schema.category_schema import CategoryA
from sqlalchemy.orm import Session
router = APIRouter()
from database import get_db
from controller.category_controller import create_category,delete_category,get_by_brand,get_by_id,get_all
#######################################################
# /Create_Category
# #############################################
@router.post("/categories")
def get_categories(data:CategoryA,db:Session=Depends(get_db)):
    return  create_category(data,db)

####################################################################################################


@router.delete("/delete_category/{id}")
def deltet_categouy_by_id(id:int,db:Session=Depends(get_db)):
    return delete_category(id,db)

@router.get("/getbybrand/{brand}")
def get_by_brand_category(brand:str,db:Session=Depends(get_db)):
    return get_by_brand(brand,db)

@router.get("/getbyiid/{id}")
def category_get_by_id(id:int,db:Session=Depends(get_db)):
    return get_by_id(id,db)

@router.get("/getall")
def get_category_all(db:Session=Depends(get_db)):
    return  get_all(db)