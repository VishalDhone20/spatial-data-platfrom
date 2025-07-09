from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import SessionLocal
from app.schemas import PointCreate, PointOut
from app.crud import create_point, get_points, update_point

router = APIRouter()

async def get_db():
    async with SessionLocal() as session:
        yield session

@router.post("/points", response_model=PointOut)
async def add_point(data: PointCreate, db: AsyncSession = Depends(get_db)):
    return await create_point(db, data)

@router.get("/points", response_model=list[PointOut])
async def list_points(db: AsyncSession = Depends(get_db)):
    return await get_points(db)

@router.put("/points/{id}", response_model=PointOut)
async def update_point_api(id: int, data: PointCreate, db: AsyncSession = Depends(get_db)):
    return await update_point(db, id, data)
