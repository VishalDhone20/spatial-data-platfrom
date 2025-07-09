from sqlalchemy.future import select
from geoalchemy2.shape import from_shape
from shapely.geometry import Point as ShapelyPoint, Polygon as ShapelyPolygon
from . import models  

async def create_point(db, data):
    geom = from_shape(ShapelyPoint(data.lon, data.lat), srid=4326)
    point = models.Point(name=data.name, geom=geom)  
    db.add(point)
    await db.commit()
    await db.refresh(point)
    return point


async def create_polygon(db, data):
    geom = from_shape(ShapelyPolygon(data.coordinates), srid=4326)
    polygon = models.Polygon(name=data.name, area=geom)
    db.add(polygon)
    await db.commit()
    await db.refresh(polygon)
    return polygon

async def get_points(db):
    return (await db.execute(select(models.Point))).scalars().all()

async def get_polygons(db):
    return (await db.execute(select(models.Polygon))).scalars().all()


async def update_point(db, id, data):
    geom = from_shape(ShapelyPoint(data.lon, data.lat), srid=4326)
    result = await db.execute(select(models.Point).where(models.Point.id == id))
    point = result.scalar_one_or_none()
    if not point:
        raise HTTPException(status_code=404, detail="Point not found")
    point.name = data.name
    point.location = geom
    await db.commit()
    await db.refresh(point)
    return point

async def update_polygon(db, id, data):
    geom = from_shape(ShapelyPolygon(data.coordinates), srid=4326)
    result = await db.execute(select(models.Polygon).where(models.Polygon.id == id))
    polygon = result.scalar_one_or_none()
    if not polygon:
        raise HTTPException(status_code=404, detail="Polygon not found")
    polygon.name = data.name
    polygon.area = geom
    await db.commit()
    await db.refresh(polygon)
    return polygon


