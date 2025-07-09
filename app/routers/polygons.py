from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import SessionLocal
from app.schemas import PolygonCreate, PolygonOut
from app.crud import create_polygon, get_polygons
from app.crud import update_polygon


router = APIRouter()

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/polygons", response_model=PolygonOut)
async def add_polygon(data: PolygonCreate, db: AsyncSession = Depends(get_db)):
    return await create_polygon(db, data)

@router.get("/polygons", response_model=list[PolygonOut])
async def list_polygons(db: AsyncSession = Depends(get_db)):
    return await get_polygons(db)

@router.put("/polygons/{id}", response_model=PolygonOut)
async def update_polygon_api(id: int, data: PolygonCreate, db: AsyncSession = Depends(get_db)):
    return await update_polygon(db, id, data)

