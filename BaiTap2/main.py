from fastapi import FastAPI,Depends,HTTPException,status
from sqlalchemy.orm import Session
from database import get_db,Base,engine
from sqlalchemy import text
from pydantic import BaseModel
from typing import Optional,Any
from datetime import datetime,timezone
from fastapi.requests import Request
from smart_home_services import create_smart_home,get_all_smart_home,get_detail_smart_home
from schemas import SmartHomeRequestDTO

app = FastAPI()

Base.metadata.create_all(bind = engine)

class APIResponse(BaseModel):
    statusCode : int
    message   : str
    data       : Optional[Any]
    error      : Optional[Any]
    timestamp  : datetime
    path       : str

def success_response(statusCode:int, message:str, data:Optional[Any],request:Request)->APIResponse:
    return APIResponse(
        statusCode=statusCode,
        message=message,
        data= data,
        error=None,
        timestamp=datetime.now(timezone.utc),
        path=request.url.path
    )

def fail_response(statusCode:int, message:str, error:Optional[Any],request:Request)->APIResponse:
    return APIResponse(
        statusCode=statusCode,
        message=message,
        data= None,
        error=error,
        timestamp=datetime.now(timezone.utc),
        path=request.url.path
    )

@app.get("/root")
def check_connection():
    return {
        "message":"Kết nối API thành công"
    }

@app.get("/test-connection")
def test_connection(db:Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "message":"Kết nối thành công DAtabase"
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Kết nối không thành công Lỗi : {e}")
    

@app.post("/smart-home-plans",response_model=APIResponse)
def create_smart_home_func(smart_home:SmartHomeRequestDTO,request:Request, db:Session = Depends(get_db)):
    smart_homes = create_smart_home(smart_home,db)
    if not smart_homes:
        return fail_response(status.HTTP_400_BAD_REQUEST,"Create fail", "Không thêm mới được",request)
    
    return success_response(status.HTTP_201_CREATED,"Thêm mới thành công nhà thông minh",SmartHomeRequestDTO.model_validate(smart_homes),request)
    
@app.get("/smart-home-plans",response_model=APIResponse)
def get_smart_home_all(request:Request,db:Session = Depends(get_db)):
    smart_homes = get_all_smart_home(db)
    response = [ SmartHomeRequestDTO.model_validate(sm) for sm in smart_homes]
    return success_response(
        status.HTTP_200_OK,"Lấy danh sách nhà thông minh thành công",response,request
    )

@app.get("/smart-home-plans/{plan_id}",response_model=APIResponse)
def get_smart_home_detail(plan_id,request:Request,db:Session = Depends(get_db)):
    smart_homes = get_detail_smart_home(plan_id,db)
    if not smart_homes:
        return fail_response(status.HTTP_404_NOT_FOUND,"Get fail","Plan id not found",request)
    return success_response(
        status.HTTP_200_OK,"Lấy danh sách nhà thông minh thành công",SmartHomeRequestDTO.model_validate(smart_homes),request
    )


    