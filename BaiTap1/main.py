from fastapi import FastAPI,Depends,HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import Base,engine,get_db
from parking_services import create_parking_slot
from schema import ParkingRequestDTO
from pydantic import BaseModel
from typing import Optional,Any
from datetime import datetime,timezone
from fastapi.requests import Request

app = FastAPI(
    title="API quản lý chỗ đậu xe",
    summary="QUẢN LÝ CHỖ ĐẬU XE SIÊU VIP",
    version="2.3.1.0"
)

class APIResponse (BaseModel):
    statusCode : int
    message    : str
    data       : Optional[Any]
    error      : Optional[Any]
    timestamp  : datetime
    path       : str

def success_response(statusCode:int, message:str, data:Optional[Any] , request:Request)->APIResponse:
    return APIResponse(
        statusCode  = statusCode,
        message     = message,
        data        = data,
        error       = None,
        timestamp   = datetime.now(timezone.utc),
        path        = request.url.path

    )

def fail_response(statusCode:int, message:str, error : Optional[Any], request:Request)->APIResponse:
    return APIResponse(
        statusCode  = statusCode,
        message     = message,
        data        = None,
        error       = error,
        timestamp   = datetime.now(timezone.utc),
        path        = request.url.path

    )

Base.metadata.create_all(bind = engine)

@app.get("/root")
def check_connection():
    return {
        "message":"Kết nối fast api thành công"
    }

@app.get("/test-connection")
def test_connection(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "message":"kết nối thành công database"
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Lỗi không kết nối được {e}")

@app.post("/parking_slots",response_model=APIResponse)
def create_parking_slot_func(parking_slot : ParkingRequestDTO,request : Request , db : Session = Depends(get_db)):
    result = create_parking_slot(parking_slot= parking_slot, db = db)
    return success_response(
        status.HTTP_201_CREATED,
        "Thêm mới chỗ đậu thành công",
        ParkingRequestDTO.model_validate(result),
        request
    )