from database import Base
from sqlalchemy import Integer,String,Column

####################################################################################################

####################################################################################################
# CustomerOtp

class Otp(Base):
    __tablename__="otp"
    otp_id=Column(Integer,primary_key=True)
    email=Column(String,nullable=False,unique=True)
    otps=Column(Integer,unique=True,nullable=False)
    
    
    
