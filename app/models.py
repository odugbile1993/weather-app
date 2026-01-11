from sqlalchemy import Column, Integer, String, Float, Date
from app.database import Base


class WeatherQuery(Base):
    __tablename__ = "weather_queries"

    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, index=True)
    start_date = Column(Date)
    end_date = Column(Date)
    temperature = Column(Float)
