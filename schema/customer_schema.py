from pydantic import BaseModel,EmailStr
###############################
class CustomerA(BaseModel):
    full_Name:str
    email:EmailStr
    password:str
    address:str
    phone:str
    pin_code:int
    city:str
    state:str
    gender:str
   ###############################
class ProfileA(BaseModel):
    bio:str
    user_name:str
    customer_id:int
    
 ###############################   
class responecustomer(BaseModel):
    id:int
    full_Name:str
    
 ###############################   
class Update_customer(BaseModel):
    email:str|None=None
    password:str|None=None
    full_Name:str|None=None
###############################
class LoginACustomer(BaseModel):
    email:str
    password:str
    
    ###############################