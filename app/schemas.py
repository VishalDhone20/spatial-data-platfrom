from pydantic import BaseModel, Field
from typing import List, Annotated

class PointCreate(BaseModel):
    name: str
    lon: float
    lat: float

class PolygonCreate(BaseModel):
    name: str
    coordinates: Annotated[List[List[float]], Field(min_items=4)]  

class PointOut(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }

class PolygonOut(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }
