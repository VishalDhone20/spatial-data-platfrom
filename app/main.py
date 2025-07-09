from fastapi import FastAPI
from app.routers import points, polygons
from app.database import Base, engine
from app.wait_for_db import wait_for_postgres

app = FastAPI()

@app.on_event("startup")
async def startup():
    await wait_for_postgres()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(points.router)
app.include_router(polygons.router)
