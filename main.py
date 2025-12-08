from fastapi import FastAPI
app=FastAPI()

from router.manufacturer_router import router as manufacturer_router
from router.Otp_router import  router as customer_otp_router
from router.otp_manufacturer import router as manufacturerotp_router
from router.category_router import router as category_router
from router.customer_router import router as customer_router
from router.order_router import router as order_router 
from router.product_router import router as product_router
from database import Base,engine

Base.metadata.create_all(bind=engine)



app.include_router(manufacturer_router)
app.include_router(manufacturerotp_router)
app.include_router(customer_otp_router)
app.include_router(category_router)
app.include_router(customer_router)
app.include_router(order_router)
app.include_router(product_router)
