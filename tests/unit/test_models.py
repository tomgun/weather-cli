"""Test weather data models."""

from datetime import date, datetime

import pytest
from pydantic import ValidationError

from weather_cli.models import ForecastDay, WeatherCurrent, WeatherForecast


class TestWeatherCurrent:
    """Test WeatherCurrent model."""

    def test_valid_weather_current(self):
        """Test creating valid current weather."""
        weather = WeatherCurrent(
            city="London",
            country="GB",
            temperature=15.5,
            feels_like=14.2,
            condition="Clouds",
            description="overcast clouds",
            humidity=82,
            wind_speed=4.5,
            timestamp=datetime(2026, 1, 3, 12, 0, 0),
        )
        assert weather.city == "London"
        assert weather.temperature == 15.5
        assert weather.humidity == 82

    def test_missing_required_fields(self):
        """Test that required fields must be provided."""
        with pytest.raises(ValidationError):
            WeatherCurrent(city="London")


class TestForecastDay:
    """Test ForecastDay model."""

    def test_valid_forecast_day(self):
        """Test creating valid forecast day."""
        forecast = ForecastDay(
            date=date(2026, 1, 4),
            temp_min=10.0,
            temp_max=18.0,
            condition="Rain",
            description="light rain",
            precipitation_chance=70,
        )
        assert forecast.temp_max == 18.0
        assert forecast.precipitation_chance == 70

    def test_default_precipitation(self):
        """Test default precipitation chance is 0."""
        forecast = ForecastDay(
            date=date(2026, 1, 4),
            temp_min=10.0,
            temp_max=18.0,
            condition="Clear",
            description="clear sky",
        )
        assert forecast.precipitation_chance == 0


class TestWeatherForecast:
    """Test WeatherForecast model."""

    def test_valid_weather_forecast(self):
        """Test creating valid weather forecast."""
        forecasts = [
            ForecastDay(
                date=date(2026, 1, 4),
                temp_min=10.0,
                temp_max=15.0,
                condition="Clouds",
                description="few clouds",
            ),
            ForecastDay(
                date=date(2026, 1, 5),
                temp_min=12.0,
                temp_max=17.0,
                condition="Clear",
                description="clear sky",
            ),
        ]
        forecast = WeatherForecast(
            city="Paris",
            country="FR",
            forecasts=forecasts,
        )
        assert forecast.city == "Paris"
        assert len(forecast.forecasts) == 2
        assert forecast.forecasts[0].temp_max == 15.0

    def test_empty_forecasts_list(self):
        """Test forecast with empty list."""
        forecast = WeatherForecast(
            city="Berlin",
            country="DE",
            forecasts=[],
        )
        assert len(forecast.forecasts) == 0
