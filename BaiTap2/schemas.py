from pydantic import BaseModel,ConfigDict,Field

class SmartHomeRequestDTO(BaseModel):
    id: int
    plan_code : str 
    plan_name : str
    device_quantity : int = Field(gt=0)
    price : float = Field(gt=0)

    model_config = ConfigDict(from_attributes=True)

