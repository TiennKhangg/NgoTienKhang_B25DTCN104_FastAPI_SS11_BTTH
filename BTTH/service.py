from sqlalchemy.orm import Session
from models import parking_models
from schema import parking_schema

def create_parking(db: Session, parking: parking_schema):
    new_parking = parking_models(
        slot_code=parking.slot_code,
        zone_name=parking.zone_name,
        max_weight=parking.max_weight,
        is_available=parking.is_available
        
            
    )
    db.add(new_parking)
    db.commit()
    db.refresh(new_parking)
    return {
        "id": new_parking.id,
        "slot_code": new_parking.slot_code,
        "zone_name": new_parking.zone_name,
        "max_weight": new_parking.max_weight,
        "is_available": "Còn trống" if new_parking.is_available == 1 else "Đã có xe"
    }

def find_parking_by_id(db: Session, slot_id: int ):
    return db.query(parking_models).filter(parking_models.id == slot_id).first()

def show_all(db: Session):
    return db.query(parking_models).all()
        