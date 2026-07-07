from pydantic import BaseModel, Field
from datetime import datetime
class parking_schema(BaseModel):
    slot_code : str = Field(...,max_length=50)
    zone_name : str = Field(...,max_length= 255)
    max_weight : int = Field(...)
    is_available : int
