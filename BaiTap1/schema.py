from pydantic import BaseModel,Field,ConfigDict


class ParkingRequestDTO(BaseModel):
    id : int 
    slot_code : str
    zone_name : str
    max_weight : int
    is_available : bool = Field(default=1)

    model_config = ConfigDict(from_attributes=True)

