from model import ShipmentModel
from ss12.btth.schema import ShipmentUpdate
from sqlalchemy.orm import Session
from fastapi import HTTPException,status

def update_shipment_service(db:Session, shipment_id:int, shipment_update:ShipmentUpdate):
    shipment = (db.query(ShipmentModel).filter(ShipmentModel.id == shipment_id).first())
    if not shipment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    
    shipment.receiver_name = shipment_update.receiver_name
    shipment.delivery_address = shipment_update.delivery_address

    db.commit()
    db.refresh(shipment)
    return shipment


