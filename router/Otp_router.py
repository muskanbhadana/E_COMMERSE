from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session 
from database import get_db
router=APIRouter()
from controller.Otp_controller import sendotp,forgot_password,reset_password

# ########################################################################################################################################################################################################
from schema.Otp_schema import OtpA,Forget_password,Reset_password
###################################################
# post-----------------1
# #################################################
@router.post("/sendotpCustomer")
def send_otp(data:OtpA,db:Session=Depends(get_db)):
    return sendotp(data,db)
####################################################
# forget-----------------------2
# ################################################
@router.patch("/checkoptCustomer")
def forget_password(data:Forget_password,db:Session=Depends(get_db)):
    return forgot_password(data,db)
####################################################
# Reset_password
# ################################################
@router.patch("/resetpasswordcustomer")
def user_password_reset(data:Reset_password,db:Session=Depends(get_db)):
    return reset_password(data,db)

####################################################################################################
####################################################################################################