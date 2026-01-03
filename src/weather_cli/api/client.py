"""Open-Meteo API client."""

from __future__ import annotations

import logging
from datetime import date, datetime
from typing import Any, Dict

import requests
from requests.exceptions import RequestException

from weather_cli.models import ForecastDay, WeatherCurrent, WeatherForecast

logger = logging.getLogger(__name__)


class APIClient:
    """Client for Open-Meteo API (no API key required)."""

    def __init__(self, api_key: str = "", base_url: str = "https://api.open-meteo.com/v1"):
        """
        Initialize API client.

        Args:
            api_key: Not used for Open-Meteo (kept for compatibility)
            base_url: API base URL
        """
        self.api_key = api_key  # Not used but kept for compatibility
        self.base_url = base_url
        self.timeout = 10  # seconds
        self.geocoding_url = "https://geocoding-api.open-meteo.com/v1"

    def _geocode_city(self, city: str) -> tuple[float, float, str]:
        """
        Get coordinates for a city name.

        Args:
            city: City name

        Returns:
            Tuple of (latitude, longitude, formatted_city_name)

        Raises:
            ValueError: If city not found
        """
        url = f"{self.geocoding_url}/search"
        params = {"name": city, "count": 1, "language": "en", "format": "json"}

        try:
            response = requests.get(url, params=params, timeout=self.timeout)
            if response.status_code != 200:
                raise ValueError(f"Geocoding error: {response.status_code}")

            data = response.json()
            if not data.get("results"):
                raise ValueError(f"City not found: {city}")

            result = data["results"][0]
            return (
                result["latitude"],
                result["longitude"],
                f"{result['name']}, {result.get('country', '')}",
            )
        except RequestException as e:
            raise ConnectionError(f"Network error: {e}")

    def get_current(self, city: str) -> WeatherCurrent:
        """
        Fetch current weather for a city.

        Args:
            city: City name

        Returns:
            WeatherCurrent object

        Raises:
            ValueError: If city not found or API error
            ConnectionError: If network error occurs
        """
        # Get coordinates for city
        lat, lon, city_formatted = self._geocode_city(city)

        url = f"{self.base_url}/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m",
            "timezone": "auto",
        }

        try:
            response = requests.get(url, params=params, timeout=self.timeout)

            if response.status_code == 429:
                raise ValueError("API rate limit exceeded. Please try again later.")
            elif response.status_code != 200:
                raise ValueError(f"API error: {response.status_code}")

            data = response.json()
            return self._parse_current_weather(data, city_formatted)

        except RequestException as e:
            raise ConnectionError(f"Network error: {e}")

    def get_forecast(self, city: str, days: int = 5) -> WeatherForecast:
        """
        Fetch weather forecast for a city.

        Args:
            city: City name
            days: Number of days to forecast (default: 5)

        Returns:
            WeatherForecast object

        Raises:
            ValueError: If city not found or API error
            ConnectionError: If network error occurs
        """
        # Get coordinates for city
        lat, lon, city_formatted = self._geocode_city(city)

        url = f"{self.base_url}/forecast"
        params = {
            "latitude": lat,
            "longitude": lon,
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": days,
        }

        try:
            response = requests.get(url, params=params, timeout=self.timeout)

            if response.status_code == 429:
                raise ValueError("API rate limit exceeded. Please try again later.")
            elif response.status_code != 200:
                raise ValueError(f"API error: {response.status_code}")

            data = response.json()
            return self._parse_forecast(data, city_formatted)

        except RequestException as e:
            raise ConnectionError(f"Network error: {e}")

    def _weather_code_to_condition(self, code: int) -> tuple[str, str]:
        """
        Convert WMO weather code to condition and description.

        Args:
            code: WMO weather code

        Returns:
            Tuple of (condition, description)
        """
        # WMO Weather interpretation codes
        if code == 0:
            return ("Clear", "clear sky")
        elif code in (1, 2, 3):
            return ("Clouds", "partly cloudy")
        elif code in (45, 48):
            return ("Fog", "foggy")
        elif code in (51, 53, 55):
            return ("Drizzle", "drizzle")
        elif code in (61, 63, 65):
            return ("Rain", "rain")
        elif code in (71, 73, 75):
            return ("Snow", "snow")
        elif code in (95, 96, 99):
            return ("Thunderstorm", "thunderstorm")
        else:
            return ("Unknown", "unknown")

    def _parse_current_weather(self, data: Dict[str, Any], city_name: str) -> WeatherCurrent:
        """Parse API response to WeatherCurrent model."""
        current = data["current"]
        condition, description = self._weather_code_to_condition(current["weather_code"])

        # Split city name and country
        parts = city_name.split(", ")
        city = parts[0] if parts else city_name
        country = parts[1] if len(parts) > 1 else ""

        return WeatherCurrent(
            city=city,
            country=country,
            temperature=current["temperature_2m"],
            feels_like=current["apparent_temperature"],
            condition=condition,
            description=description,
            humidity=current["relative_humidity_2m"],
            wind_speed=current["wind_speed_10m"],
            timestamp=datetime.fromisoformat(current["time"]),
        )

    def _parse_forecast(self, data: Dict[str, Any], city_name: str) -> WeatherForecast:
        """Parse API response to WeatherForecast model."""
        daily = data["daily"]

        # Split city name and country
        parts = city_name.split(", ")
        city = parts[0] if parts else city_name
        country = parts[1] if len(parts) > 1 else ""

        forecasts = []
        for i in range(len(daily["time"])):
            condition, description = self._weather_code_to_condition(daily["weather_code"][i])
            forecasts.append(
                ForecastDay(
                    date=date.fromisoformat(daily["time"][i]),
                    temp_min=daily["temperature_2m_min"][i],
                    temp_max=daily["temperature_2m_max"][i],
                    condition=condition,
                    description=description,
                    precipitation_chance=int(daily.get("precipitation_probability_max", [0])[i] if i < len(daily.get("precipitation_probability_max", [])) else 0),
                )
            )

        return WeatherForecast(
            city=city,
            country=country,
            forecasts=forecasts,
        )
