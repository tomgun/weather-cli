"""Weather display formatter using rich library."""

from typing import Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from weather_cli.models import WeatherCurrent, WeatherForecast


class WeatherFormatter:
    """Format and display weather data in terminal."""

    def __init__(self, console: Optional[Console] = None):
        """
        Initialize formatter.

        Args:
            console: Rich Console instance (creates new one if not provided)
        """
        self.console = console or Console()

    def display_current(self, weather: WeatherCurrent):
        """
        Display current weather with colored output.

        Args:
            weather: Current weather data
        """
        icon = self._get_weather_icon(weather.condition)
        temp_color = self._get_temp_color(weather.temperature)

        # Create formatted content
        title = f"{icon} Weather in {weather.city}, {weather.country}"

        content = Text()
        content.append("🌡  Temperature: ", style="bold")
        content.append(f"{weather.temperature:.1f}°C", style=f"bold {temp_color}")
        content.append(f" (feels like {weather.feels_like:.1f}°C)\n", style=temp_color)

        content.append("☁  Condition: ", style="bold")
        content.append(f"{weather.condition}\n", style="cyan")

        content.append("📝 Description: ", style="bold")
        content.append(f"{weather.description}\n")

        content.append("💧 Humidity: ", style="bold")
        content.append(f"{weather.humidity}%\n", style="blue")

        content.append("💨 Wind Speed: ", style="bold")
        content.append(f"{weather.wind_speed} m/s\n", style="cyan")

        content.append("\n🕐 Updated: ", style="dim")
        content.append(f"{weather.timestamp.strftime('%Y-%m-%d %H:%M:%S')}", style="dim")

        # Display in panel
        panel = Panel(content, title=title, border_style="blue", padding=(1, 2))
        self.console.print(panel)

    def display_forecast(self, forecast: WeatherForecast):
        """
        Display weather forecast in table format.

        Args:
            forecast: Weather forecast data
        """
        self.console.print(
            f"\n[bold blue]📅 {len(forecast.forecasts)}-Day Forecast for "
            f"{forecast.city}, {forecast.country}[/bold blue]\n"
        )

        table = Table(show_header=True, header_style="bold magenta", border_style="blue")
        table.add_column("Date", style="cyan", width=12)
        table.add_column("Condition", width=15)
        table.add_column("Temp Range", justify="center", width=15)
        table.add_column("Precip.", justify="center", width=10)

        for day in forecast.forecasts:
            icon = self._get_weather_icon(day.condition)
            temp_min_color = self._get_temp_color(day.temp_min)
            temp_max_color = self._get_temp_color(day.temp_max)

            date_str = day.date.strftime("%a, %b %d")
            condition_str = f"{icon} {day.condition}"
            temp_str = (
                f"[{temp_min_color}]{day.temp_min:.0f}°[/{temp_min_color}] - "
                f"[{temp_max_color}]{day.temp_max:.0f}°[/{temp_max_color}]"
            )
            precip_str = f"{day.precipitation_chance}%"

            if day.precipitation_chance > 50:
                precip_str = f"[yellow]{precip_str}[/yellow]"
            elif day.precipitation_chance > 0:
                precip_str = f"[dim]{precip_str}[/dim]"

            table.add_row(date_str, condition_str, temp_str, precip_str)

        self.console.print(table)

    def _get_weather_icon(self, condition: str) -> str:
        """
        Get weather icon for condition.

        Args:
            condition: Weather condition name

        Returns:
            Unicode weather icon
        """
        icons = {
            "Clear": "☀️",
            "Clouds": "☁️",
            "Rain": "🌧️",
            "Drizzle": "🌦️",
            "Thunderstorm": "⛈️",
            "Snow": "🌨️",
            "Mist": "🌫️",
            "Fog": "🌫️",
            "Haze": "🌫️",
        }
        return icons.get(condition, "🌡️")

    def _get_temp_color(self, temperature: float) -> str:
        """
        Get color for temperature value.

        Args:
            temperature: Temperature in Celsius

        Returns:
            Rich color name
        """
        if temperature >= 25:
            return "bright_red"
        elif temperature >= 15:
            return "bright_yellow"
        elif temperature >= 5:
            return "bright_cyan"
        else:
            return "bright_blue"
