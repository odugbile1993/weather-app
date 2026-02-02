from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app.services.geocode_service import geocode_location
from app.services.weather_service import (
    get_weather_by_coordinates,
    get_5_day_forecast
)

from app.database import engine, get_db
from app import models
from app.schemas import WeatherQueryCreate
from app.models import WeatherQuery

app = FastAPI(title="Weather App")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Create database tables
models.Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"message": "Weather App is running"}


@app.get("/weather")
def get_weather(location: str):
    try:
        lat, lon = geocode_location(location)

        current_weather = get_weather_by_coordinates(lat, lon)
        five_day_forecast = get_5_day_forecast(lat, lon)

        return {
            "location": location,
            "coordinates": {
                "lat": lat,
                "lon": lon
            },
            "current_weather": current_weather,
            "five_day_forecast": five_day_forecast
        }

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Internal server error"
        )


@app.post("/queries")
def create_weather_query(
    query: WeatherQueryCreate,
    db: Session = Depends(get_db)
):
    # 1. Validate date range
    if query.start_date > query.end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date must be before or equal to end_date"
        )

    # 2. Validate location
    try:
        lat, lon = geocode_location(query.location)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Location not found"
        )

    # 3. Fetch temperature
    weather = get_weather_by_coordinates(lat, lon)
    temperature = weather["temperature"]

    # 4. Create DB record
    db_query = WeatherQuery(
        location=query.location,
        start_date=query.start_date,
        end_date=query.end_date,
        temperature=temperature
    )

    db.add(db_query)
    db.commit()
    db.refresh(db_query)

    return {
        "id": db_query.id,
        "location": db_query.location,
        "start_date": db_query.start_date,
        "end_date": db_query.end_date,
        "temperature": db_query.temperature
    }


@app.get("/queries")
def read_weather_queries(db: Session = Depends(get_db)):
    queries = db.query(WeatherQuery).all()

    return [
        {
            "id": q.id,
            "location": q.location,
            "start_date": q.start_date,
            "end_date": q.end_date,
            "temperature": q.temperature
        }
        for q in queries
    ]


@app.put("/queries/{query_id}")
def update_weather_query(
    query_id: int,
    query: WeatherQueryCreate,
    db: Session = Depends(get_db)
):
    # Find existing record
    db_query = db.query(WeatherQuery).filter(WeatherQuery.id == query_id).first()

    if not db_query:
        raise HTTPException(status_code=404, detail="Query not found")

    # Validate date range
    if query.start_date > query.end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date must be before or equal to end_date"
        )

    # Validate location
    try:
        lat, lon = geocode_location(query.location)
    except ValueError:
        raise HTTPException(status_code=404, detail="Location not found")

    # Recalculate temperature
    weather = get_weather_by_coordinates(lat, lon)
    temperature = weather["temperature"]

    # Update fields
    db_query.location = query.location
    db_query.start_date = query.start_date
    db_query.end_date = query.end_date
    db_query.temperature = temperature

    db.commit()
    db.refresh(db_query)

    return {
        "id": db_query.id,
        "location": db_query.location,
        "start_date": db_query.start_date,
        "end_date": db_query.end_date,
        "temperature": db_query.temperature
    }


@app.delete("/queries/{query_id}")
def delete_weather_query(
    query_id: int,
    db: Session = Depends(get_db)
):
    db_query = db.query(WeatherQuery).filter(WeatherQuery.id == query_id).first()

    if not db_query:
        raise HTTPException(status_code=404, detail="Query not found")

    db.delete(db_query)
    db.commit()

    return {
        "message": f"Weather query with id {query_id} deleted successfully"
    }


