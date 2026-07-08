from fastapi import FastAPI,Depends
from Service_update import update_shipment_service
from ss12.btth.schema import ShipmentUpdate
from sqlalchemy.orm import Session
from database import get_db
app =FastAPI()

@app.put("/shipments/{shipment_id}")

def update_shipment(shipment_id:int,shipment_update:ShipmentUpdate,db:Session = Depends(get_db)):
    updated_shipment = update_shipment_service(db=db,shipment_id=shipment_id,shipment_update=shipment_update)

    return{
        "message":"Update complete!",
        "data":update_shipment
    }