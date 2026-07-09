from models import SmartHomeModel
from schemas import SmartHomeRequestDTO
from sqlalchemy.orm import Session
from fastapi import HTTPException



def create_smart_home(smart_home : SmartHomeRequestDTO,db:Session):
    try:
        new_smart_home = SmartHomeModel(
            plan_code = smart_home.plan_code,
            plan_name = smart_home.plan_name,
            device_quantity = smart_home.device_quantity,
            price   = smart_home.price
        
        ) 

        db.add(new_smart_home)
        db.commit()
        db.refresh(new_smart_home)

        return new_smart_home
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400,detail=f"Lỗi từ hệ thống {e}")

def get_all_smart_home(db:Session):
    return db.query(SmartHomeModel).all()

def get_detail_smart_home(smart_home_id: int,db:Session):
    return db.query(SmartHomeModel).filter(SmartHomeModel.id == smart_home_id).first()