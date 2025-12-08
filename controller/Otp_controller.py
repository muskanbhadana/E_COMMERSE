

from fastapi import HTTPException
from sqlalchemy.orm import Session
from controller.manufacturer_controller import Hash_password,verify_password
import random

####################################################################################################

def OtpCreate():
    otp=random.randint(1000,9999)
    return otp




# Otp                        Otp                       Otp
# ######################################################################################################################################################
######################################################################################################################################################
from schema.Otp_schema import OtpA,Forget_password,Reset_password
from model.Otp_model import Otp

from model.customer_model import Customer

def OtpCreate():
    otp=random.randint(1000,9999)
    return otp
#################################################
# SendOtp-------------1
# ###################################################

def sendotp(data:OtpA,db:Session):
    otp=db.query(Customer).filter(Customer.email==data.email).first()
    if not otp:
        raise HTTPException(status_code=400,detail="not valid users email")
    generated_otp=random.randint(1000,9999)
    new_otp=Otp(
        email=data.email,
        otps=generated_otp
    )
    db.add(new_otp)
    db.commit()
    db.refresh(new_otp)
    return {"message": "OTP sent successfully", "otp": generated_otp}
###########################################
# Forget_password-----------------------2
# #########################################################

def forgot_password(data:Forget_password,db:Session):
    lost_password=db.query(Customer).filter(Customer.email==data.email).first()
    if not lost_password:
        raise HTTPException(status_code=400,detail="NOt valid user eamil")
    if len(data.new_password) < 8:
        raise HTTPException(status_code=400,detail="not valid password lenght")
    otp_check=db.query(Otp).filter(Otp.otps==data.otps).first()
    if otp_check:
        db.delete(otp_check)
        db.commit()
        
    if not otp_check:
        raise HTTPException(status_code=404,detail="not valid opt ")
    lost_password.password= Hash_password(data.new_password)
    
    db.add(lost_password)
    db.commit()
    db.refresh(lost_password)

    return lost_password
################################################
#  Reaet_password--------------------------3
# ####################################################

def reset_password(data:Reset_password,db:Session):
    user_reset = db.query(Customer).filter(Customer.email == data.email).first()
    if not user_reset:
        raise HTTPException(status_code=404, detail="User not found")
    if not verify_password(data.old_password,user_reset.password):
        raise HTTPException(status_code=400,detail="not valid user old password")
    if len(data.new_password) < 8:
        raise HTTPException(status_code=400,detail="not valid user new password lenght .")
    otp_check=db.query(Otp).filter(Otp.otps==data.otps).first()
    if otp_check:
        db.delete(otp_check)
        db.commit()
    if not otp_check:
        raise HTTPException(status_code=404,detail="not valid opt ")
    user_reset.password=Hash_password(data.new_password)
    db.add(user_reset)
    db.commit()
    db.refresh(user_reset)
    return user_reset






