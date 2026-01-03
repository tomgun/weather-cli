"""Weather data models."""

from datetime import date as date_type
from datetime import datetime
from typing import List

from pydantic import BaseModel, Field


class WeatherCurrent(BaseModel):
    """Current weather data model."""

    city: str = Field(..., description="City name")
    country: str = Field(..., description="Country code")
    temperature: float = Field(..., description="Temperature in Celsius")
    feels_like: float = Field(..., description="Feels like temperature in Celsius")
    condition: str = Field(..., description="Weather condition (e.g., Clear, Clouds)")
    description: str = Field(..., description="Detailed weather description")
    humidity: int = Field(..., description="Humidity percentage")
    wind_speed: float = Field(..., description="Wind speed in m/s")
    timestamp: datetime = Field(..., description="Data timestamp")


class ForecastDay(BaseModel):
    """Single day forecast data."""

    date: date_type = Field(..., description="Forecast date")
    temp_min: float = Field(..., description="Minimum temperature in Celsius")
    temp_max: float = Field(..., description="Maximum temperature in Celsius")
    condition: str = Field(..., description="Weather condition")
    description: str = Field(..., description="Detailed weather description")
    precipitation_chance: int = Field(default=0, description="Precipitation probability %")


class WeatherForecast(BaseModel):
    """Multi-day weather forecast."""

    city: str = Field(..., description="City name")
    country: str = Field(..., description="Country code")
    forecasts: List[ForecastDay] = Field(..., description="List of forecast days")
