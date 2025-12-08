from fastapi import APIRouter,Depends,UploadFile,File,Form
from sqlalchemy.orm import Session 
from database import get_db
router=APIRouter()
from schema.customer_schema import CustomerA,responecustomer,Update_customer,LoginACustomer

from controller.customer_controller import customer_user_controller,get_customer_by_id_controller,get_all_customer_controller,update_customer_controller,delete_customer_controller,create_profile,get_profile_image

from controller.customer_controller import token_chenk,get_token
###########################################
# Create_post--------1
# #########################################################

@router.post("/signupcustomer", response_model=responecustomer)
def register_user(register_in: CustomerA, db: Session = Depends(get_db)):
    return customer_user_controller(register_in, db)

###################################################
# get_all----------------2
# #################################################

@router.get("/getallcustomer")
def get_all_register(current_user:str = Depends(token_chenk),db: Session = Depends(get_db) ):
    return get_all_customer_controller(db)
#####################################################
# get_by_id---------------3
# ###############################################


@router.get("/customer_get_by_id/{id}")
def get_user_by_id(id: int, db: Session = Depends(get_db),current_user:str = Depends(token_chenk)):
    return get_customer_by_id_controller(id, db)
# 🎉 DONE!

#####################################################
# ## Update_Customer----4
# #############################################


@router.patch("/update_customer/{id}", response_model=responecustomer)
def update_register(id: int, data: Update_customer, db: Session = Depends(get_db)):
    return update_customer_controller(id, data, db)


########################################
# delete---------5
# ############################################################
@router.delete("/deletecustomer/{id}", response_model=responecustomer)
def delete_register(id: int, db: Session = Depends(get_db)):
    return delete_customer_controller(id, db)


################################################
# Login--------------6
# ####################################################
@router.post("/loginusercustomer/")
def login_user(login_in: LoginACustomer, db: Session = Depends(get_db)):
    token = get_token(login_in, db)
    return {"access_token": token}


#################################################################################################### 
# -------------------- Create profile (POST) --------------------7
####################################################################################################
@router.post("/")
async def upload_profile(
    file: UploadFile = File(...),
    bio: str = Form(...),
    customer_id: int = Form(...),
    description: str = Form(...),
    db: Session = Depends(get_db)
):
    return await create_profile(file, bio, customer_id, description, db)

###########################################
# -------------------- Get profile image (GET) ----------------8----
# #########################################################
@router.get("/{customer_id}")
def get_image(customer_id: int, db: Session = Depends(get_db)):
    return get_profile_image(customer_id, db)

###################################################
# delete-----------------9
# #################################################
from controller.customer_controller import delete_profile
@router.delete("/delete_profile/{id}")
def profile_delete(id:int,db:Session=Depends(get_db)):
    return  delete_profile(id,db)
      
      
      
      
from controller.customer_controller import logout_user_controller

@router.post("/logout")
def logout_route(token: str = Depends(token_chenk)):
    return logout_user_controller(token)
