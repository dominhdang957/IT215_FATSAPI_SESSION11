from schema import ParkingRequestDTO 
from fastapi import HTTPException
from model import ParkingModel
from sqlalchemy.orm import Session


def create_parking_slot(parking_slot : ParkingRequestDTO, db : Session ):
    try:
        new_parking_slot = ParkingModel(
            id = parking_slot.id,
            slot_code = parking_slot.slot_code,
            zone_name = parking_slot.zone_name,
            max_weight = parking_slot.max_weight,
            is_available = parking_slot.is_available
        )

        db.add(new_parking_slot)
        db.commit()
        db.refresh(new_parking_slot)
        return new_parking_slot
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=f"lỗi không thêm mới được {e}")