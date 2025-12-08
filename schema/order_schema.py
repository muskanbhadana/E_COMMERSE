


from pydantic import BaseModel
from typing import Optional,List

class OrderA(BaseModel):
    product_id:int
    product_name:List[str]
    customer_id:int
    product_quantity:int
    

###############################
    
class UpdateOrder(BaseModel):
    product_name:List[str]|None=None
    
