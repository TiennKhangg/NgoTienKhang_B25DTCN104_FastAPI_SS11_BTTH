from fastapi import FastAPI, Depends
from datetime import datetime
from sqlalchemy.orm import Session
from schema import *
from service import create_parking,find_parking_by_id,show_all
from database import *
Base.metadata.create_all(bind=engine)
app = FastAPI()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally: db.close()

@app.post("/parking-slots")
def create_new_parking( parking : parking_schema,db: Session = Depends(get_db)):
    new_parking = create_parking(db, parking)
    return{
        "statusCode": 201,
        "message" : "Thêm vị trí đỗ xe thành công",
        "error" : None,
        "data" : new_parking,
        "path": "/parking-slots",
        "timestamp" : datetime.now()
    }

@app.get("/parking-slots/{slot_id}")
def find_parking( slot_id : int, db: Session = Depends(get_db)):
    parking = find_parking_by_id(db,slot_id)
    if parking is None:
        return {
            "status_code":404,
            "message": "Parking slot not found",
            "error": "Not Found",
            "data": None,
            "path": "/parking-slots/{slot_id}",
            "timestamp": datetime.now()
        }
    
@app.get("/parking-slots")
def get_all_parking(db: Session = Depends(get_db)):
    parkings = show_all(db)
    return {
        "statusCode": 200,
        "message": "Lấy danh sách vị trí đỗ xe thành công",
        "error": None,
        "data": [
            {
                "id": p.id,
                "slot_code": p.slot_code,
                "zone_name": p.zone_name,
                "max_weight": p.max_weight,
                "is_available": "Còn trống" if p.is_available == 1 else "Đã có xe"
            }
            for p in parkings
        ],
        "path": "/parking-slots",
        "timestamp": datetime.now()
    }