# TECH_SPEC - Weather CLI Tool

Purpose: define *how* we will build it with enough clarity to implement incrementally and testably.

## Scope
- In scope: CLI application with API client, caching, terminal formatting, configuration management
- Out of scope: Web interface, mobile apps, historical data, weather alerts, multiple units

## Features in scope (IDs)
- Feature registry: `spec/FEATURES.md`
- Implemented by this spec:
  - F-0001: API client with configuration
  - F-0002: Caching layer
  - F-0003: Current weather display
  - F-0004: Next-day forecast
  - F-0005: 5-day forecast

## NFRs in scope (IDs) (optional but recommended)
- NFR registry: `spec/NFR.md` (to be created)
- Addressed by this spec:
  - Performance: <2s for cached, <5s for API calls
  - Security: API key never in code
  - Reliability: Graceful error handling

## Architecture overview
- Style: Modular monolith (single CLI app with clear module boundaries)
- Key constraints from `STACK.md`:
  - Python 3.12+
  - 100% TDD approach
  - uv for dependency management
  - pytest for testing
- Diagrams: TBD in `docs/architecture/diagrams/`

## Architecture changelog
Track major architectural changes over time:

### 2026-01-03: Initial architecture design
- Reason: Project initialization
- Affected features: All (F-0001 through F-0005)
- Migration status: planned
- Breaking changes: N/A (initial design)

## Components (responsibilities + boundaries)

### CLI Interface (src/cli.py)
- Responsibilities:
  - Parse command-line arguments (Click framework)
  - Coordinate between cache, API client, and formatter
  - Handle command flow and user interaction
- Inputs/outputs:
  - Input: Command args (city, --forecast, --days)
  - Output: Formatted weather display or error message
- Test seam: Mock cache and API client

### API Client (src/api/client.py)
- Responsibilities:
  - Fetch weather data from OpenWeatherMap API
  - Handle HTTP errors and retries
  - Validate API responses
- Inputs/outputs:
  - Input: City name, API key, request type (current/forecast)
  - Output: Structured weather data (pydantic models)
- Test seam: Mock HTTP requests with responses library

### Cache Manager (src/cache/manager.py)
- Responsibilities:
  - Store/retrieve weather data with timestamps
  - Implement 5-minute TTL
  - Handle cache hits/misses
- Inputs/outputs:
  - Input: Cache key (city + type), weather data
  - Output: Cached data or None
- Test seam: Use in-memory cache or temp file for tests

### Data Models (src/models/weather.py)
- Responsibilities:
  - Define weather data structure (pydantic)
  - Validate API responses
  - Provide type safety
- Inputs/outputs:
  - Input: Raw API JSON
  - Output: Validated model instances
- Test seam: Direct model instantiation tests

### Formatter (src/formatter/display.py)
- Responsibilities:
  - Render weather data with rich library
  - Generate colored ASCII graphics
  - Format temperature, conditions, forecasts
- Inputs/outputs:
  - Input: Weather data models
  - Output: Formatted console output
- Test seam: Capture rich console output for assertions

### Config Manager (src/config/manager.py)
- Responsibilities:
  - Load API key from file or environment
  - Validate configuration
  - Provide config defaults
- Inputs/outputs:
  - Input: Config file path or env vars
  - Output: Config object with API key
- Test seam: Mock file system and environment

## Data model / state

### WeatherCurrent (pydantic model)
```python
- city: str
- country: str
- temperature: float  # Celsius
- feels_like: float
- condition: str  # e.g., "Clear", "Clouds", "Rain"
- description: str
- humidity: int  # percentage
- wind_speed: float  # m/s
- timestamp: datetime
```

### WeatherForecast (pydantic model)
```python
- city: str
- country: str
- forecasts: List[ForecastDay]
```

### ForecastDay (pydantic model)
```python
- date: date
- temp_min: float
- temp_max: float
- condition: str
- description: str
- precipitation_chance: int  # percentage
```

### Config (pydantic model)
```python
- api_key: str
- cache_ttl: int = 300  # seconds
- api_base_url: str = "https://api.openweathermap.org/data/2.5"
```

### Cache storage
- SQLite database: `~/.cache/weather-cli/cache.db`
- Table: `weather_cache`
  - key (TEXT PRIMARY KEY): f"{city}:{type}"
  - data (TEXT): JSON-serialized weather data
  - timestamp (INTEGER): Unix timestamp
  - expires_at (INTEGER): Unix timestamp

## Interfaces

### External APIs
- OpenWeatherMap API v2.5
  - Current weather: `GET /weather?q={city}&appid={key}&units=metric`
  - 5-day forecast: `GET /forecast?q={city}&appid={key}&units=metric`
  - Rate limit: 60 calls/minute (free tier)

### Internal module interfaces
- `APIClient.get_current(city: str) -> WeatherCurrent`
- `APIClient.get_forecast(city: str, days: int) -> WeatherForecast`
- `CacheManager.get(key: str) -> Optional[dict]`
- `CacheManager.set(key: str, data: dict, ttl: int) -> None`
- `Formatter.display_current(weather: WeatherCurrent) -> None`
- `Formatter.display_forecast(forecast: WeatherForecast) -> None`
- `ConfigManager.load() -> Config`

## Error handling & failure modes

### Network failure
- Detection: requests.RequestException
- Handling: Check cache for stale data, show user-friendly error
- Test: Mock network timeout

### Invalid city name
- Detection: API returns 404
- Handling: Clear error message "City not found: {city}"
- Test: Mock 404 response

### API rate limit exceeded
- Detection: API returns 429
- Handling: Inform user, suggest using cache or waiting
- Test: Mock 429 response

### Missing API key
- Detection: Config validation fails
- Handling: Clear setup instructions printed to user
- Test: Empty config file

### Cache corruption
- Detection: SQLite error or JSON parse error
- Handling: Clear cache, fallback to API
- Test: Corrupt cache file

## Testing strategy (required)

### Unit tests
- All modules tested in isolation
- Mock external dependencies (HTTP, file system, time)
- Location: `tests/unit/test_{module}.py`
- Coverage target: >90%

### Integration tests
- Test API client with real HTTP (using responses library)
- Test cache with temp SQLite database
- Test CLI with Click's test runner
- Location: `tests/integration/`

### Acceptance/E2E tests (if any)
- Full command flow tests
- Test with mock API server
- Location: `tests/e2e/` (optional for MVP)

### Non-functional testing (if relevant)
- Performance: Measure cache hit rate, response times
- Security: Verify API key not logged or leaked
- Reliability: Test error recovery paths

## Observability (if relevant)
- Logs/metrics/traces:
  - Cache hit/miss metrics
  - API call timing
  - Error rates by type
  - (Initially: simple logging with Python logging module)

## Rollout & migration (if relevant)
- Steps:
  1. PyPI release
  2. Installation via `pip install weather-cli` or `uv tool install weather-cli`
  3. User runs `weather --setup` for initial config
- Backwards compatibility: N/A (initial release)

## Risks & open questions
- Risk: SQLite concurrency if used by multiple processes (unlikely for CLI)
- Risk: OpenWeatherMap API changes breaking integration
- Question: Should cache survive across app upgrades?
- Question: Support for proxy configuration?
