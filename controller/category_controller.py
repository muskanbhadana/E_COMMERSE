

from sqlalchemy.orm import Session,selectinload
from fastapi import HTTPException
from model.category_model import Category
from schema.category_schema import CategoryA



def create_category(categery_in:CategoryA,db:Session):
    category_create=db.query(Category).filter(Category.brand==categery_in.brand).first()
    if category_create:
        raise HTTPException(status_code=404,detail="not valid brand name")
    new_category_create=Category(
        brand=categery_in.brand,
        gender=categery_in.gender
        
    )
    db.add(new_category_create)
    db.commit()
    db.refresh(new_category_create)
    return new_category_create



def delete_category(id:int,db:Session):
    check_category=db.query(Category).filter(Category.id==id).first()
    if not check_category:
        raise HTTPException(status_code=404,detail="not valid category id ")
    db.delete(check_category)
    db.commit()
    return{
        "message":"data delete."
    }
    
def get_by_brand(brand:str,db:Session):
    get_by_brand_category=db.query(Category).filter(Category.brand==brand).first()
    if not get_by_brand_category: 
        raise  HTTPException(status_code=404,detail="not valid brand")
    return {
        "message":"Get By Id ",
        "get all":get_by_brand_category
    }


def get_by_id(id:int,db:Session):
    get_by_id_category=db.query(Category).filter(Category.id==id).first()
    if not get_by_id_category: 
        raise  HTTPException(status_code=404,detail="not valid id")
    return {
        "message":"Get By Id ",
        "get all":get_by_id_category
    }


def get_all(db:Session):
    get_all_category=db.query(Category).all()
    if not get_all_category:
        raise HTTPException(status_code=404,detail="not any category ")
    return get_all_category