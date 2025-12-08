
import io
from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session
from fastapi.responses import StreamingResponse

Max_image = 4 * 1024 * 1024
Allow_content_type = ["image/png", "image/jpeg", "image/jpg", "image/gif"]


from typing import Optional
from datetime import timedelta,datetime
from jose import jwt,JWTError
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
from database import get_db 
secu=OAuth2PasswordBearer(tokenUrl="/login")
from fastapi import HTTPException
from sqlalchemy.orm import Session
from schema.customer_schema import CustomerA,LoginACustomer
from passlib.context import CryptContext
from model.customer_model import Customer,Profile
# , Profile
EXPIRY=60*24
secrate_key="Hello  I am Muskan"
ALGORITHAM= "HS256"


Hashed_password=CryptContext(schemes= ["argon2", "bcrypt"],
    deprecated="auto"
)
    #    hash password
# ####################################################################################################

def Hash_password(simple_password:str):
    return Hashed_password.hash(simple_password)

##############################################
def verify_password(simple_password:str,new_password:str):
    return Hashed_password.verify (simple_password,new_password)
#####################################################################################################
# Create Customer ---------1
####################################################################################################
def customer_user_controller(register_in: CustomerA, db: Session):
    user = db.query(Customer).filter(Customer.email == register_in.email).first()
    
    if user:
        raise HTTPException(status_code=400, detail="Email already exists")

    if len(register_in.password) < 8:
        raise HTTPException( status_code=400, detail="Password must be at least 8 characters long" )

    hashed_pass = Hashed_password.hash(register_in.password)

    new_user = Customer(
        full_Name=register_in.full_Name,
        email=register_in.email,
        password=hashed_pass,
        address=register_in.address,
        phone=register_in.phone,
        pin_code=register_in.pin_code,
        city=register_in.city,
        state=register_in.state,
        gender=register_in.gender
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ################################################
# get all customer-------------2
# ####################################################

def get_all_customer_controller(db: Session):
    users = db.query(Customer).all()

    if not users:
        raise HTTPException(status_code=400, detail="No users found")

    return users

################################################
# get customer_by id -------------3
# ####################################################

def get_customer_by_id_controller(id: int, db: Session):
    user = db.query(Customer).filter(Customer.id == id).first()


    if not user:
        raise HTTPException(status_code=400, detail="Invalid user ID")

    return user
###############################################
# Customer Update by id-------------4
# #####################################################


def update_customer_controller(id: int, data, db: Session):
    # Check if user exists
    user = db.query(Customer).filter(Customer.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="Not valid user id for update")

    # Convert only provided fields
    update_data = data.dict(exclude_unset=True)

    # Apply updates
    for key, value in update_data.items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)

    return user
#############################################
# Customer delete ---------------5
# #######################################################

def delete_customer_controller(id: int, db: Session):
    user = db.query(Customer).filter(Customer.id == id).first()

    if not user:
        raise HTTPException(status_code=404, detail="Invalid user ID")

    db.delete(user)
    db.commit()

    return user
################################################
# Create Token---------------------6
# ####################################################


def auth(db:Session,email:str,password:str)  :
    user=db.query(Customer).filter(Customer.email==email).first()
    if  not user:
        return  False
    very=Hashed_password.verify(password,user.password) 
    if not very:
       return False
    return user





def create_token(data:dict,expiry:Optional[timedelta]=None):
    user_data=data.copy()
    if expiry:
        expiry_time=datetime.utcnow()+expiry
        
    else:
        expiry_time=datetime.utcnow()+timedelta(minutes=Expiry)
    
    user_data.update({"exp":expiry_time})
    token=jwt.encode(user_data,SECYRITY_KEY,algorithm=ALGORITHM)
    return token
    
          
ALGORITHM = "HS256"
SECYRITY_KEY="hell everyone how are you "
Expiry=60*24


def get_token(user_data:LoginACustomer,db:Session=Depends(get_db)):
    user=auth(db,user_data.email,user_data.password)
    if  not user :
        raise HTTPException (status_code=404,detail='email or password not match try again')
    users=create_token(data={"sub":str(user.id)},expiry=timedelta(minutes=Expiry))
    return {
        "message":"You get token successfully",
       
        "email":user.email,
        "accestoekn":users
       
    }

def token_chenk(token:str=Depends(secu),db:Session=Depends(get_db)):
    if token in blacklisted_tokens:
        raise HTTPException(status_code=401, detail="Token expired or invalid")

    cer=HTTPException(status_code=400,detail=" not valid details ")
    try:
        payload=jwt.decode(token,SECYRITY_KEY,algorithms=ALGORITHM)
        user_id=payload.get("sub")
        if user_id is None:
             return cer
    except JWTError:
        return cer
    user=db.query(Customer).filter(Customer.id==int(user_id)).first()
    if user is None:
        return cer
    return user

blacklisted_tokens = set()

def logout_user_controller(token: str):
    blacklisted_tokens.add(token)
    print("///////////////////////////////////////////////////////",blacklisted_tokens)
    
    return {"message": "Logout successful",
            "token":blacklisted_tokens}
###############################################
# Create Profile with Image ------------7
# #####################################################

async def create_profile(file: UploadFile, bio: str, customer_id: int, description: str, db: Session):
    # Check if customer already has profile
    existing_user = db.query(Profile).filter(Profile.customer_id == customer_id).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User ID already exists")

    # Read file
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="File is empty")

    # File type check
    if file.content_type not in Allow_content_type:
        raise HTTPException(status_code=400, detail="Invalid file type")

    # File size check
    if len(content) > Max_image:
        raise HTTPException(status_code=400, detail="File size exceeds 4MB limit")

    # Save to DB
    new_user = Profile(
        customer_id=customer_id,
        bio=bio,
        description=description,
        image=content,
        image_content_type=file.content_type,
        file_name=file.filename,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "Image uploaded successfully",
        "id": new_user.id,
        "filename": new_user.file_name,
        "size": len(content),
        "content_type": new_user.image_content_type
    }

##############################################
# Get Profile Image --------------8
# ######################################################
def get_profile_image(customer_id: int, db: Session):
    user = db.query(Profile).filter(Profile.customer_id == customer_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not user.image:
        raise HTTPException(status_code=404, detail="Image not found")

    return StreamingResponse(io.BytesIO(user.image), media_type=user.image_content_type)

# #############################################
# delete_image-------------9
# #######################################################
def delete_profile(id:int,db:Session):
    delete_customer_prfile=db.query(Profile).filter(Profile.id==id).first()
    if not delete_customer_prfile:
        raise HTTPException(status_code=404,detail="not valid user prodile id")
    db.delete(delete_customer_prfile)
    db.commit()
    return {
        "message":"User profile"
    }


