from database import Base
from sqlalchemy import Integer,String,Column,DateTime
from datetime import datetime
####################################################################################################
# Manufacturer Otp
class OtpManufacturer(Base):
    __tablename__="otpfor_Manufacturer"
    otp_id=Column(Integer,primary_key=True)
    email=Column(String,nullable=False,unique=True)
    otps=Column(Integer,unique=True,nullable=False)
    created_ad=Column(DateTime,default=datetime.utcnow())
    