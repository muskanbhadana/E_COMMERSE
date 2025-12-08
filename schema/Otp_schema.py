from pydantic import BaseModel

# class OtpAManufacturer(BaseModel):
#     email:str
#    ###############################
# class ManufacturerForget_password(BaseModel):
#     email:str
#     new_password:str
#     otps:int
#    ############################### 
# class ManufacturerReset_password(BaseModel):
#     email:str
#     old_password:str
#     new_password:str
#     otps:int
    
####################################################################################################
from pydantic import BaseModel

class OtpA(BaseModel):
    email:str
###############################
class Forget_password(BaseModel):
    email:str
    new_password:str
    otps:int
  ###############################  
class Reset_password(BaseModel):
    email:str
    old_password:str
    new_password:str
    otps:int
    
    ####################################################################################################