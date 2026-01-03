# STATUS.md

<!-- format: status-v0.1.0 -->

Purpose: the living "truth" of where the project is today.

## Current session state (optional, for mid-session tracking)
- Session: 2026-01-03 (Implementation complete)
- Feature: All MVP features (F-0001 to F-0005)
- Phase: Complete - ready for use
- Completed this session:
  - Implemented all 5 features with TDD
  - All 51 tests passing
  - Full integration of API client, cache, formatter, CLI
  - Config management with env var and file support
  - SQLite caching with 5-min TTL
  - Rich terminal output with colored ASCII graphics
- Next immediate step:
  - Get OpenWeatherMap API key
  - Try the CLI: `weather London`
- Blockers: None

## Current focus
- MVP complete and ready for use!
None - MVP complete!

## Next up
- Get user feedback
- Consider enhancements: Fahrenheit support, weather alerts, location autodetection
- F-0002: OpenWeatherMap API client with caching
- F-0003: Current weather display with rich terminal output

## Roadmap (lightweight)
- Near-term:
  - Complete project initialization
  - Implement API client with TDD
  - Add caching layer (5-min TTL)
  - Build terminal formatter with colored output
  - Current weather command
- Later:
  - Next-day forecast
  - 5-day forecast
  - ASCII graphics enhancement
  - PyPI distribution setup

## Known issues / risks
- OpenWeatherMap API rate limiting on free tier (60 calls/min)
- Need secure API key storage strategy

## Decisions needed
- Cache storage: SQLite vs JSON file (lean towards SQLite for reliability)
- Config file location: ~/.config/weather/ vs ~/.weather/
- ASCII graphics style/library choices

## Release notes (optional)
- v0.1.0 (planned): Initial release with current weather and basic forecasts
