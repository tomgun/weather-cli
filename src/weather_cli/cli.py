"""Main CLI entry point."""

import logging
import sys

import click

from weather_cli.api import APIClient
from weather_cli.cache import CacheManager
from weather_cli.config import ConfigManager
from weather_cli.formatter import WeatherFormatter

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)


@click.command()
@click.argument("city")
@click.option("--forecast", is_flag=True, help="Show 5-day forecast")
@click.option("--tomorrow", is_flag=True, help="Show tomorrow's forecast")
@click.option("--days", type=int, default=5, help="Number of forecast days (with --forecast)")
def main(city: str, forecast: bool, tomorrow: bool, days: int) -> None:
    """Fetch and display weather information for CITY."""
    try:
        # Load configuration
        config = ConfigManager.load()

        # Initialize components
        api_client = APIClient(api_key=config.api_key, base_url=config.api_base_url)
        cache_manager = CacheManager()
        formatter = WeatherFormatter()

        if forecast:
            # Show multi-day forecast
            _show_forecast(city, api_client, cache_manager, formatter, days)
        elif tomorrow:
            # Show tomorrow's forecast
            _show_tomorrow(city, api_client, cache_manager, formatter)
        else:
            # Show current weather
            _show_current(city, api_client, cache_manager, formatter, config.cache_ttl)

    except ValueError as e:
        click.secho(f"❌ Error: {e}", fg="red", err=True)
        sys.exit(1)
    except ConnectionError as e:
        click.secho(f"❌ Connection error: {e}", fg="red", err=True)
        click.echo("Please check your internet connection and try again.")
        sys.exit(1)
    except Exception as e:
        click.secho(f"❌ Unexpected error: {e}", fg="red", err=True)
        logger.exception("Unexpected error occurred")
        sys.exit(1)


def _show_current(city: str, api: APIClient, cache: CacheManager, fmt: WeatherFormatter, ttl: int):
    """Show current weather with caching."""
    cache_key = f"{city.lower()}:current"

    # Try cache first
    cached_data = cache.get(cache_key)
    if cached_data:
        logger.info(f"Cache hit for {city} current weather")
        # Reconstruct model from cached data
        from weather_cli.models import WeatherCurrent

        weather = WeatherCurrent(**cached_data)
        fmt.display_current(weather)
        click.echo("[dim]⚡ From cache[/dim]", err=True)
        return

    # Fetch from API
    logger.info(f"Cache miss for {city}, fetching from API")
    weather = api.get_current(city)

    # Cache the result (use mode='json' to serialize dates)
    cache.set(cache_key, weather.model_dump(mode='json'), ttl=ttl)

    # Display
    fmt.display_current(weather)


def _show_tomorrow(city: str, api: APIClient, cache: CacheManager, fmt: WeatherFormatter):
    """Show tomorrow's forecast."""
    cache_key = f"{city.lower()}:forecast:2"

    # Try cache first
    cached_data = cache.get(cache_key)
    if cached_data:
        logger.info(f"Cache hit for {city} forecast")
        from weather_cli.models import WeatherForecast

        forecast = WeatherForecast(**cached_data)
        # Show only tomorrow
        if forecast.forecasts:
            from weather_cli.models import WeatherForecast as WF

            tomorrow_forecast = WF(
                city=forecast.city,
                country=forecast.country,
                forecasts=forecast.forecasts[:1],
            )
            fmt.display_forecast(tomorrow_forecast)
            click.echo("[dim]⚡ From cache[/dim]", err=True)
        return

    # Fetch from API
    logger.info(f"Fetching forecast for {city}")
    forecast = api.get_forecast(city, days=2)

    # Cache the result (use mode='json' to serialize dates)
    cache.set(cache_key, forecast.model_dump(mode='json'), ttl=300)

    # Show only tomorrow
    if forecast.forecasts:
        from weather_cli.models import WeatherForecast as WF

        tomorrow_forecast = WF(
            city=forecast.city,
            country=forecast.country,
            forecasts=forecast.forecasts[:1],
        )
        fmt.display_forecast(tomorrow_forecast)


def _show_forecast(city: str, api: APIClient, cache: CacheManager, fmt: WeatherFormatter, days: int):
    """Show multi-day forecast."""
    cache_key = f"{city.lower()}:forecast:{days}"

    # Try cache first
    cached_data = cache.get(cache_key)
    if cached_data:
        logger.info(f"Cache hit for {city} {days}-day forecast")
        from weather_cli.models import WeatherForecast

        forecast = WeatherForecast(**cached_data)
        fmt.display_forecast(forecast)
        click.echo("[dim]⚡ From cache[/dim]", err=True)
        return

    # Fetch from API
    logger.info(f"Fetching {days}-day forecast for {city}")
    forecast = api.get_forecast(city, days=days)

    # Cache the result (use mode='json' to serialize dates)
    cache.set(cache_key, forecast.model_dump(mode='json'), ttl=300)

    # Display
    fmt.display_forecast(forecast)


if __name__ == "__main__":
    main()
