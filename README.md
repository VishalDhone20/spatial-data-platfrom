#  Spatial Data Platform Backend API (Docker Powered) 

This backend allows you to store, update, and retrieve spatial data — including multiple **points** and **polygons** — using **FastAPI**, **PostgreSQL**, and **PostGIS**.

> This version is Dockerized with  `docker-compose` for instant setup magic.

---

## Features

-  Store & manage **Point** geometries
-  Store & manage **Polygon** geometries
-  Uses **PostGIS** under the hood for spatial awesomeness
-  Fully async FastAPI backend
-  Connected via SQLAlchemy + GeoAlchemy2
-  Complete Docker containerization
-  Auto-migrations and database initialization
-  Interactive API documentation with Swagger

---

##  Tech Stack

| Tool         | Use                            |
|--------------|--------------------------------|
| FastAPI      | API Framework                  |
| PostgreSQL   | Relational DB                  |
| PostGIS      | Spatial Extensions for Postgres|
| Docker       | Containerization               |
| docker-compose | Multi-container app orchestration |
| SQLAlchemy   | ORM                            |
| GeoAlchemy2  | Spatial types in ORM           |

---

##  How to Run With Docker Compose

### 1. Clone the Repo
```bash
git clone https://github.com/anandsk10/spatial-data-platform.git
cd spatial-data-platform
```

### 2.  Spin it Up!
```bash
docker-compose up --build
```

⏳ This will:
- Build the FastAPI backend container
- Pull the `postgis/postgis` PostgreSQL image
- Auto-create the spatial DB and run migrations
- Initialize PostGIS extension
- Create points and polygons tables

### 3.  Test It Out
Once everything is up:
- **Backend API**: http://localhost:8000
- **Swagger Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

##  API Endpoints

###  Points

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | `/points` | Add a new point |
| PUT    | `/points/{id}` | Update a point by ID |
| GET    | `/points` | Get all points |
| GET    | `/points/{id}` | Get a specific point |
| DELETE | `/points/{id}` | Delete a point |

###  Polygons

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST   | `/polygons` | Add a new polygon |
| PUT    | `/polygons/{id}` | Update a polygon by ID |
| GET    | `/polygons` | Get all polygons |
| GET    | `/polygons/{id}` | Get a specific polygon |
| DELETE | `/polygons/{id}` | Delete a polygon |

---

##  Sample Request Bodies

###  Add Point
```json
{
  "name": "My Point",
  "description": "A sample point in Bangalore",
  "lon": 77.5946,
  "lat": 12.9716
}
```

###  Update Point
```json
{
  "name": "Updated Point",
  "description": "Updated description",
  "lon": 78.4000,
  "lat": 13.1234
}
```

###  Add Polygon
```json
{
  "name": "My Polygon",
  "description": "A sample polygon area",
  "coordinates": [
    [77.0, 12.0],
    [78.0, 12.0],
    [78.0, 13.0],
    [77.0, 13.0],
    [77.0, 12.0]
  ]
}
```

###  Update Polygon
```json
{
  "name": "Updated Polygon",
  "description": "Updated polygon description",
  "coordinates": [
    [77.5, 12.5],
    [78.5, 12.5],
    [78.5, 13.5],
    [77.5, 13.5],
    [77.5, 12.5]
  ]
}
```

---

##  Folder Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── wait_for_db.py
│   └── routers/
│       ├── __init__.py
│       ├── points.py
│       └── polygons.py
├── initdb/
│   └── init.sql
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

##  Database Schema

The application automatically creates the following tables:

### Points Table
```sql
CREATE TABLE IF NOT EXISTS points (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    description TEXT,
    geom GEOMETRY(POINT, 4326),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Polygons Table
```sql
CREATE TABLE IF NOT EXISTS polygons (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    description TEXT,
    geom GEOMETRY(POLYGON, 4326),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

##  Configuration & Environment

### Environment Variables
The application uses the following environment variables (set in `docker-compose.yml`):

| Variable | Default Value | Description |
|----------|---------------|-------------|
| `POSTGRES_DB` | `spatial_db` | Database name |
| `POSTGRES_USER` | `postgres` | Database user |
| `POSTGRES_PASSWORD` | `password` | Database password |
| `DATABASE_URL` | `postgresql://postgres:password@db:5432/spatial_db` | Full database URL |

### Docker Compose Services
- **app**: FastAPI backend service
- **db**: PostgreSQL with PostGIS extensions

---

##  Development Setup

### With Docker (Production-like)
```bash
docker-compose up --build
```

---

##  Testing

### Using curl
```bash
# Add a point
curl -X POST "http://localhost:8000/points" \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Point", "lon": 77.5946, "lat": 12.9716}'

# Get all points
curl -X GET "http://localhost:8000/points"

# Update a point
curl -X PUT "http://localhost:8000/points/1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Point", "lon": 78.4000, "lat": 13.1234}'

# Add a polygon
curl -X POST "http://localhost:8000/polygons" \
  -H "Content-Type: application/json" \
  -d '{"name": "Test Polygon", "coordinates": [[77.0, 12.0], [78.0, 12.0], [78.0, 13.0], [77.0, 13.0], [77.0, 12.0]]}'

# Get all polygons
curl -X GET "http://localhost:8000/polygons"


# Update a polygon
curl -X PUT "http://localhost:8000/polygons/1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Updated Polygon", "coordinates": [[77.5, 12.5], [78.5, 12.5], [78.5, 13.5], [77.5, 13.5], [77.5, 12.5]]}'

```



### Using Swagger UI
Visit http://localhost:8000/docs for interactive API testing.

---

##  Assumptions Made

- Coordinates are in `[longitude, latitude]` format
- Polygons must be closed rings (first point == last point)
- Tables are created automatically on app startup
- Uses SRID 4326 (WGS84) coordinate system
- Database connection waits for PostgreSQL to be ready
- All timestamps are in UTC

---

##  Deployment

### Production Considerations
- Use environment variables for sensitive data
- Set up proper logging
- Configure reverse proxy (nginx)
- Set up SSL certificates
- Use production-grade database settings
- Implement proper error handling and validation

### Docker Hub
Build and push to Docker Hub:
```bash
docker build -t your-username/spatial-api:latest .
docker push your-username/spatial-api:latest
```

---

##  Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure PostgreSQL container is running
   - Check database credentials in `docker-compose.yml`

2. **PostGIS Extension Error**
   - Verify `postgis/postgis` image is used
   - Check `init.sql` execution

3. **Port Already in Use**
   - Change port mapping in `docker-compose.yml`
   - Kill existing processes: `docker-compose down`

### Logs
```bash
# View logs
docker-compose logs app
docker-compose logs db

# Follow logs
docker-compose logs -f app
```

---

##  API Documentation

### Response Format
All responses follow this structure:
```json
{
  "id": 1,
  "name": "Point Name",
  "description": "Point Description",
  "coordinates": [77.5946, 12.9716],
  "created_at": "2024-01-01T00:00:00Z",
  "updated_at": "2024-01-01T00:00:00Z"
}
```

### Error Responses
```json
{
  "detail": "Error message here"
}
```

---


##  Future Enhancements

- [ ] Add spatial queries (intersections, distances)
- [ ] Implement authentication and authorization
- [ ] Add data validation and sanitization
- [ ] Support for more geometry types (LineString, MultiPolygon)
- [ ] Add pagination for large datasets
- [ ] Implement caching with Redis
- [ ] Add comprehensive testing suite
- [ ] Support for different coordinate systems

---

## Support

If you encounter any issues or have questions:
- Open an issue on GitHub
- Check the documentation at http://localhost:8000/docs
- Review the logs with `docker-compose logs`

---
