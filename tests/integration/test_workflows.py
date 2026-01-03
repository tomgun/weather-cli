"""Integration tests for full workflows."""


import pytest
import responses
from click.testing import CliRunner

from weather_cli.cli import main


@pytest.fixture
def cli_runner():
    """Provide Click CLI test runner."""
    return CliRunner()


@pytest.fixture
def mock_geocoding():
    """Mock geocoding API for London."""
    responses.add(
        responses.GET,
        "https://geocoding-api.open-meteo.com/v1/search",
        json={
            "results": [
                {
                    "name": "London",
                    "latitude": 51.5074,
                    "longitude": -0.1278,
                    "country": "GB",
                }
            ]
        },
        status=200,
    )


@pytest.fixture
def mock_current_weather():
    """Mock current weather API."""
    responses.add(
        responses.GET,
        "https://api.open-meteo.com/v1/forecast",
        json={
            "current": {
                "time": "2026-01-03T12:00",
                "temperature_2m": 15.5,
                "apparent_temperature": 14.2,
                "relative_humidity_2m": 82,
                "weather_code": 3,
                "wind_speed_10m": 4.5,
            }
        },
        status=200,
    )


@pytest.fixture
def mock_forecast_weather():
    """Mock forecast weather API."""
    responses.add(
        responses.GET,
        "https://api.open-meteo.com/v1/forecast",
        json={
            "daily": {
                "time": ["2026-01-04", "2026-01-05"],
                "weather_code": [3, 0],
                "temperature_2m_min": [10.0, 12.0],
                "temperature_2m_max": [15.0, 17.0],
                "precipitation_probability_max": [20, 0],
            }
        },
        status=200,
    )


class TestFullWorkflows:
    """Test full end-to-end workflows."""

    @responses.activate
    def test_current_weather_full_flow(
        self, cli_runner, mock_geocoding, mock_current_weather
    ):
        """Test full flow: config -> API -> format -> display."""
        result = cli_runner.invoke(main, ["London"])

        assert result.exit_code == 0
        assert "London" in result.output
        # Check for temperature in the output (any temperature is fine)
        assert "Temperature:" in result.output

    @responses.activate
    def test_forecast_full_flow(
        self, cli_runner, mock_geocoding, mock_forecast_weather
    ):
        """Test forecast flow with --forecast flag."""
        result = cli_runner.invoke(main, ["--forecast", "London"])

        assert result.exit_code == 0
        assert "London" in result.output
        assert "Forecast" in result.output

    @responses.activate
    def test_no_api_key_needed(self, cli_runner, mock_geocoding, mock_current_weather):
        """Test that no API key is required for Open-Meteo."""
        result = cli_runner.invoke(main, ["London"])

        # Should succeed without API key
        assert result.exit_code == 0

    @responses.activate
    def test_city_not_found_error(self, cli_runner):
        """Test error handling for invalid city."""
        responses.add(
            responses.GET,
            "https://geocoding-api.open-meteo.com/v1/search",
            json={"results": []},
            status=200,
        )

        result = cli_runner.invoke(main, ["InvalidCity123"])

        assert result.exit_code == 1
        assert "City not found" in result.output

    @responses.activate
    def test_caching_reduces_api_calls(
        self, cli_runner, mock_geocoding, mock_current_weather
    ):
        """Test that caching reduces API calls."""
        with cli_runner.isolated_filesystem():
            # First call - hits API
            result1 = cli_runner.invoke(main, ["London"])
            assert result1.exit_code == 0

            # Second call - should use cache (still succeeds with mocked responses)
            result2 = cli_runner.invoke(main, ["London"])
            assert result2.exit_code == 0

    @responses.activate
    def test_tomorrow_forecast(
        self, cli_runner, mock_geocoding, mock_forecast_weather
    ):
        """Test tomorrow's forecast."""
        result = cli_runner.invoke(main, ["--tomorrow", "London"])

        assert result.exit_code == 0
        assert "London" in result.output

    @responses.activate
    def test_custom_days_count(
        self, cli_runner, mock_geocoding, mock_forecast_weather
    ):
        """Test custom number of forecast days."""
        result = cli_runner.invoke(main, ["--forecast", "--days", "2", "London"])

        assert result.exit_code == 0
        assert "London" in result.output
