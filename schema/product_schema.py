from pydantic import BaseModel
from typing import List

############################### 
class ProductA(BaseModel):
    product_name: str
    selling_price: int
    MRP: int
    discount: int
    stock_quantity:int
    
     
    brand:str
    gender:str
    manufacturer_id:int


    
############################### 
class ProductUpdate(BaseModel):
    selling_price:int|None=None
    discount:int|None=None
    MRP:int|None=None
  
####################################################################################################

class ProductSearch(BaseModel):
    product_id: int | None = None
    product_name: str | None = None

###############################