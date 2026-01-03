# PRODUCT.md

Purpose: what we're building, what's done, and what's next. No ceremony, no IDs, just shared context for humans + agents.

## What we're building
A command-line weather tool that fetches and displays weather information for any city. Users can view current conditions, next-day forecast, and a 5-day outlook with colored terminal output featuring ASCII graphics. The tool caches API responses for 5 minutes to minimize external API calls and provides a smooth, fast user experience with temperature displayed in Celsius.

## Core capabilities
- [x] User can query current weather for any city
- [x] User can view next-day weather forecast
- [x] User can view 5-day weather forecast
- [x] System displays temperature in Celsius
- [x] System shows colored ASCII graphics in terminal
- [x] System caches API responses for 5 minutes
- [x] App handles API key configuration (file or env var)
- [x] App provides graceful error handling for network failures
- [x] App handles API rate limits gracefully

## Technical approach
- Stack: Python 3.12 with Click, rich, requests, pydantic (see STACK.md)
- Architecture: Single CLI application with modular components (API client, cache, formatter, CLI interface)
- Key decisions:
  - OpenWeatherMap API for weather data (free tier)
  - Local SQLite or JSON file for caching
  - uv for dependency management and project setup
  - rich library for colored terminal output
  - 100% TDD approach (tests first)

## In scope (for now)
- Current weather display
- Next-day forecast
- 5-day forecast
- Celsius temperature only
- Basic ASCII weather graphics
- 5-minute caching
- Configuration file for API key

## Out of scope (for now)
- Fahrenheit or other temperature units
- Historical weather data
- Weather alerts/notifications
- Multiple city comparison
- Graphical UI
- Mobile app

## Rough phases
1. **MVP**: Current weather query with basic display, API integration, caching
2. **Next**: Next-day and 5-day forecasts, enhanced ASCII graphics
3. **Later**: Configuration management, error recovery improvements, PyPI distribution

## Notes
- TDD is mandatory: write tests first for all features
- Keep CLI interface simple and intuitive
- Focus on performance: minimize API calls via caching
- ASCII graphics should enhance readability without cluttering output

