from fastapi import APIRouter, Depends
from database import get_db
from sqlalchemy.orm import Session
from controller.order_controller import create_order,get_order,delete_order,get_all
router=APIRouter()
from schema.order_schema import OrderA
#####################################################
# delete------------1
# ###############################################

@router.delete("/deleteorder")
def order_delete(id:int,db:Session=Depends(get_db)):
    return delete_order(id,db)
##################################################
# post order-----------------2
# ##################################################

@router.post("/order")
def create_order_route(data: OrderA, db: Session = Depends(get_db)):
    return create_order(data, db)
###################################################
# getby order d---------------------3
# #################################################

@router.get("/order_get_by_id/{id}")
def order_get_by_id(id:int,db:Session=Depends(get_db)):
    return get_order(id,db)


#####################################################
# pudate------------4
# ###############################################


# @router.patch("/update_by_id")
# def order_update_by_id(id:int,data:UpdateOrder,db:Session=Depends(get_db)):
#     return update_order(id,data,db)
@router.get("/orderall")
def getorder_all(db: Session = Depends(get_db)):
    return get_all(db)
