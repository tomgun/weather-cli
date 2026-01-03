# Weather CLI

A command-line tool for fetching and displaying weather information with colored terminal output.

## Features

- 🌤️ Current weather for any city
- 📅 Next-day forecast
- 📊 5-day forecast
- 🎨 Colored ASCII graphics in terminal
- ⚡ Smart caching (5-minute TTL)
- 🔒 Secure API key management

## Installation

```bash
# Using uv (recommended)
uv pip install -e .

# Or using pip
pip install -e .
```

## Setup

No API key required! Uses [Open-Meteo](https://open-meteo.com/) free weather API.

Just install and run:

```bash
# Install
uv pip install -e .

# Use immediately
weather London
```

## Usage

```bash
# Current weather
weather London

# 5-day forecast
weather London --forecast

# Next day
weather London --tomorrow
```

## Development

This project uses **100% TDD** (Test-Driven Development). All features must have tests written first.

### Setup development environment

```bash
# Install dependencies
uv sync --all-extras

# Run tests
uv run pytest

# Run linting
uv run ruff check src/ tests/

# Run formatting
uv run ruff format src/ tests/

# Run quality checks
bash quality_checks.sh --pre-commit
```

### Project Structure

```
src/weather_cli/
├── cli.py              # Click CLI interface
├── api/                # OpenWeatherMap API client
├── cache/              # Caching layer (SQLite)
├── config/             # Configuration management
├── formatter/          # Terminal output formatting (rich)
└── models/             # Pydantic data models

tests/
├── unit/               # Unit tests
└── integration/        # Integration tests
```

## Tech Stack

- Python 3.12+
- Click (CLI framework)
- rich (colored terminal output)
- requests (HTTP client)
- pydantic (data validation)
- pytest (testing)

See [STACK.md](STACK.md) for complete technical details.

## Documentation

- [Product Overview](PRODUCT.md)
- [Architecture & Context](CONTEXT_PACK.md)
- [Technical Specification](spec/TECH_SPEC.md)
- [Features](spec/FEATURES.md)
- [Project Status](STATUS.md)

## License

MIT
