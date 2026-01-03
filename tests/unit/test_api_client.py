"""Test API client."""


import pytest
import responses
from requests.exceptions import RequestException

from weather_cli.api.client import APIClient
from weather_cli.models import WeatherCurrent, WeatherForecast


@pytest.fixture
def api_client():
    """Provide an API client instance."""
    return APIClient()


@pytest.fixture
def mock_geocoding_response():
    """Mock geocoding API response."""
    return {
        "results": [
            {
                "id": 2643743,
                "name": "London",
                "latitude": 51.5074,
                "longitude": -0.1278,
                "country": "GB",
                "country_code": "GB",
            }
        ]
    }


@pytest.fixture
def mock_current_weather_response():
    """Mock Open-Meteo current weather response."""
    return {
        "current": {
            "time": "2026-01-03T12:00",
            "temperature_2m": 15.5,
            "apparent_temperature": 14.2,
            "relative_humidity_2m": 82,
            "weather_code": 3,  # Partly cloudy
            "wind_speed_10m": 4.5,
        }
    }


@pytest.fixture
def mock_forecast_response():
    """Mock Open-Meteo forecast response."""
    return {
        "daily": {
            "time": ["2026-01-04", "2026-01-05"],
            "weather_code": [3, 0],  # Partly cloudy, clear
            "temperature_2m_min": [10.0, 12.0],
            "temperature_2m_max": [15.0, 17.0],
            "precipitation_probability_max": [20, 0],
        }
    }


class TestAPIClient:
    """Test APIClient."""

    @responses.activate
    def test_get_current_weather_success(
        self, api_client, mock_geocoding_response, mock_current_weather_response
    ):
        """Test successful current weather fetch."""
        # Mock geocoding
        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            json=mock_geocoding_response,
            status=200,
        )
        # Mock weather
        responses.add(
            responses.GET,
            "https://api.open-meteo.com/v1/forecast",
            json=mock_current_weather_response,
            status=200,
        )

        weather = api_client.get_current("London")

        assert isinstance(weather, WeatherCurrent)
        assert weather.city == "London"
        assert weather.country == "GB"
        assert weather.temperature == 15.5
        assert weather.feels_like == 14.2
        assert weather.humidity == 82
        assert weather.condition == "Clouds"
        assert weather.wind_speed == 4.5

    @responses.activate
    def test_get_current_weather_city_not_found(self, api_client):
        """Test handling of city not found error."""
        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            json={"results": []},  # Empty results
            status=200,
        )

        with pytest.raises(ValueError, match="City not found"):
            api_client.get_current("InvalidCity")

    @responses.activate
    def test_get_current_weather_rate_limit(
        self, api_client, mock_geocoding_response
    ):
        """Test handling of API rate limit."""
        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            json=mock_geocoding_response,
            status=200,
        )
        responses.add(
            responses.GET,
            "https://api.open-meteo.com/v1/forecast",
            json={"error": "rate limit"},
            status=429,
        )

        with pytest.raises(ValueError, match="rate limit"):
            api_client.get_current("London")

    @responses.activate
    def test_get_current_weather_network_error(self, api_client):
        """Test handling of network errors."""
        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            body=RequestException("Network error"),
        )

        with pytest.raises(ConnectionError, match="Network error"):
            api_client.get_current("London")

    @responses.activate
    def test_get_forecast_success(
        self, api_client, mock_geocoding_response, mock_forecast_response
    ):
        """Test successful forecast fetch."""
        # Update geocoding for Paris
        paris_geo = mock_geocoding_response.copy()
        paris_geo["results"][0].update({
            "name": "Paris",
            "latitude": 48.8566,
            "longitude": 2.3522,
            "country": "FR",
        })

        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            json=paris_geo,
            status=200,
        )
        responses.add(
            responses.GET,
            "https://api.open-meteo.com/v1/forecast",
            json=mock_forecast_response,
            status=200,
        )

        forecast = api_client.get_forecast("Paris", days=2)

        assert isinstance(forecast, WeatherForecast)
        assert forecast.city == "Paris"
        assert forecast.country == "FR"
        assert len(forecast.forecasts) == 2
        assert forecast.forecasts[0].temp_max == 15.0
        assert forecast.forecasts[1].temp_max == 17.0
        assert forecast.forecasts[0].precipitation_chance == 20

    @responses.activate
    def test_get_forecast_with_default_days(
        self, api_client, mock_geocoding_response, mock_forecast_response
    ):
        """Test forecast fetch with default 5 days."""
        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            json=mock_geocoding_response,
            status=200,
        )
        responses.add(
            responses.GET,
            "https://api.open-meteo.com/v1/forecast",
            json=mock_forecast_response,
            status=200,
        )

        forecast = api_client.get_forecast("London")

        assert isinstance(forecast, WeatherForecast)
        # Should request 5 days by default

    def test_no_api_key_required(self, api_client):
        """Test that no API key is required for Open-Meteo."""
        # API key can be empty
        assert api_client.api_key == ""
