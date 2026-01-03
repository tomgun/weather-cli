"""Test weather formatter."""

from datetime import date, datetime
from io import StringIO

import pytest
from rich.console import Console

from weather_cli.formatter.display import WeatherFormatter
from weather_cli.models import ForecastDay, WeatherCurrent, WeatherForecast


@pytest.fixture
def formatter():
    """Provide WeatherFormatter instance."""
    return WeatherFormatter()


@pytest.fixture
def sample_current_weather():
    """Provide sample current weather data."""
    return WeatherCurrent(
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


@pytest.fixture
def sample_forecast():
    """Provide sample forecast data."""
    return WeatherForecast(
        city="Paris",
        country="FR",
        forecasts=[
            ForecastDay(
                date=date(2026, 1, 4),
                temp_min=10.0,
                temp_max=15.0,
                condition="Clouds",
                description="few clouds",
                precipitation_chance=20,
            ),
            ForecastDay(
                date=date(2026, 1, 5),
                temp_min=12.0,
                temp_max=17.0,
                condition="Clear",
                description="clear sky",
                precipitation_chance=0,
            ),
        ],
    )


class TestWeatherFormatter:
    """Test WeatherFormatter."""

    def test_display_current_weather_output(self, formatter, sample_current_weather):
        """Test that current weather display produces output."""
        # Capture console output
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter.console = console

        formatter.display_current(sample_current_weather)

        output = string_io.getvalue()

        # Verify key information is present
        assert "London" in output
        assert "GB" in output
        assert "15.5" in output or "15.5°C" in output
        assert "Clouds" in output or "overcast clouds" in output
        assert "82" in output  # humidity
        assert "4.5" in output  # wind speed

    def test_display_forecast_output(self, formatter, sample_forecast):
        """Test that forecast display produces output."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter.console = console

        formatter.display_forecast(sample_forecast)

        output = string_io.getvalue()

        # Verify key information is present
        assert "Paris" in output
        assert "15.0" in output or "15°" in output  # temp max
        assert "10.0" in output or "10°" in output  # temp min
        assert "Clear" in output or "Clouds" in output

    def test_weather_icon_mapping(self, formatter):
        """Test weather condition to icon mapping."""
        assert "☀" in formatter._get_weather_icon("Clear")
        assert "☁" in formatter._get_weather_icon("Clouds")
        assert "🌧" in formatter._get_weather_icon("Rain")
        assert "⛈" in formatter._get_weather_icon("Thunderstorm")
        assert "🌨" in formatter._get_weather_icon("Snow")
        assert "🌫" in formatter._get_weather_icon("Mist")

    def test_weather_icon_default(self, formatter):
        """Test default weather icon for unknown condition."""
        icon = formatter._get_weather_icon("UnknownCondition")
        # Should return the default icon (thermometer emoji with or without variation selector)
        assert "🌡" in icon

    def test_temperature_color_hot(self, formatter):
        """Test temperature color coding for hot weather."""
        color = formatter._get_temp_color(30.0)
        assert color in ["red", "bright_red"]

    def test_temperature_color_warm(self, formatter):
        """Test temperature color coding for warm weather."""
        color = formatter._get_temp_color(20.0)
        assert color in ["yellow", "bright_yellow"]

    def test_temperature_color_cool(self, formatter):
        """Test temperature color coding for cool weather."""
        color = formatter._get_temp_color(15.0)
        assert color in ["yellow", "bright_yellow"]  # 15°C is in 15-25 range

    def test_temperature_color_cold(self, formatter):
        """Test temperature color coding for cold weather."""
        color = formatter._get_temp_color(0.0)
        assert color in ["blue", "bright_blue"]

    def test_display_handles_unicode(self, formatter, sample_current_weather):
        """Test that formatter handles unicode characters properly."""
        string_io = StringIO()
        console = Console(file=string_io, force_terminal=True, width=80)
        formatter.console = console

        # Should not raise any encoding errors
        formatter.display_current(sample_current_weather)
        output = string_io.getvalue()
        assert len(output) > 0
