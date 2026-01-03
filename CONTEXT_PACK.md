# CONTEXT_PACK.md (Template)

Purpose: a compact, durable starting point for any agent/human so they don’t need to reread the whole repo.

## One-minute overview
- What this repo is: A Python CLI tool for fetching and displaying weather (current, next-day, 5-day forecast) with colored terminal output and caching
- Main user workflow:
  - User runs `weather <city>` to get current weather
  - User runs `weather <city> --forecast` for 5-day forecast
  - System fetches from OpenWeatherMap API (or cache if fresh)
  - System displays colorful ASCII graphics in terminal
- Current top priorities:
  - Project initialization and setup (in progress)
  - Implement core weather fetching with TDD
  - Set up caching layer
  - Create terminal UI with rich library

## Where to look first (map)
- Entry points: `src/cli.py` (Click CLI interface)
- Core modules:
  - `src/api/` - OpenWeatherMap API client
  - `src/cache/` - Caching layer (SQLite or JSON)
  - `src/formatter/` - Terminal output formatting with rich
  - `src/models/` - Data models with pydantic
- Specs: `/spec/`
- Features: `spec/FEATURES.md`
- Overview: `spec/OVERVIEW.md`
- Non-functional requirements: `spec/NFR.md`
- Lessons: `spec/LESSONS.md`
- Decisionuv sync` (install dependencies)
- Run: `uv run weather <city>` (after implementation)
- Test: `uv run pytest` (all tests) or `uv run pytest tests/unit/` (unit only)
- Lint/format: `uv run ruff check src/` and `uv run ruff format src/
## How to run
- Setup: `<!-
  - CLI interface (Click) - parses commands, coordinates components
  - API client - fetches weather from OpenWeatherMap
  - Cache manager - stores/retrieves cached responses (5-min TTL)
  - Data models (pydantic) - validates and structures weather data
  - Formatter (rich) - ren (100% TDD - tests first)
- Definition of Done: see `.agentic/workflows/definition_of_done.md`
- Review checklist: see `.agentic/quality/review_checklist.md`
- Test coverage: aim for >90%
- All code must pass ruff linting

## Known risks / sharp edges
- OpenWeatherMap API rate limits (60 calls/min on free tier)
- API key management security
- Network failures need graceful handling
- Cache invalidation strategy must be reliableh from OpenWeatherMap API
  4. Store in cache with timestamp
  5. Format data with rich and display
- External dependencies:
  - OpenWeatherMap API (HTTP REST)
  - Local cache (SQLite or JSON file)

## Architecture snapshot
- Components: <!-- bullets -->
- Data flow: <!-- short bullets -->
- External dependencies: <!-- APIs, DBs -->

## Quality gates (current)
- Unit tests required: yes
- Definition of Done: see `.agentic/workflows/definition_of_done.md`
- Review checklist: see `.agentic/quality/review_checklist.md`

## Known risks / sharp edges
- <!-- bullets -->


