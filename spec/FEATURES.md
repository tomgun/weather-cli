# FEATURES - Weather CLI Tool

Purpose: a **human + machine** readable registry of features with stable IDs, status, acceptance criteria, and test coverage notes.

## Terminology (requirement vs feature)
- **Feature (F-####)** is canonical here: a ship-able capability we implement and validate. Each feature links to concrete acceptance criteria and has explicit test coverage notes.
- **Requirements are optional**:
  - If you use requirements, treat them as outcome/contract statements (often in `spec/PRD.md`) and link them from features.
  - If you don't, leave the "Requirements" field empty and rely on the feature acceptance criteria file instead.

## Status vocabulary
- `planned` | `in_progress` | `shipped` | `deprecated`

## How to reference
- Feature IDs: `F-####`, …
- Requirement IDs (optional, from PRD): `R-0001`, …
- NFR IDs (optional): `NFR-####`, …
- Task IDs (optional): `T-0001`, …

## Feature index
- F-0001: API Client with Configuration
- F-0002: Caching Layer
- F-0003: Current Weather Display
- F-0004: Next-Day Forecast
- F-0005: 5-Day Forecast

---

## F-0001: API Client with Configuration
- Parent: none
- Dependencies: none
- Complexity: M
- Status: shipped
- PRD: spec/PRD.md#requirements
- Requirements: R-0001, R-0007, R-0008, R-0009
- NFRs: Security (API key storage), Reliability (error handling)
- Acceptance: spec/acceptance/F-0001.md
- Verification:
  - Accepted: no
  - Accepted at: 
- Implementation:
  - State: complete
  - Code: `src/api/client.py`, `src/config/manager.py`
- Tests:
  - Test strategy: unit + integration
  - Unit: complete
  - Integration: complete
  - Acceptance: complete
  - Perf/realtime: n/a
- Technical debt: none
- Lessons/caveats:
  - Ensure API key never logged or printed
- Notes:
  - Must support both config file and env var
  - HTTP retry logic with exponential backoff
  - Mock OpenWeatherMap responses for tests

---

## F-0002: Caching Layer
- Parent: none
- Dependencies: none
- Complexity: M
- Status: shipped
- PRD: spec/PRD.md#requirements
- Requirements: R-0004
- NFRs: Performance (<2s cached response)
- Acceptance: spec/acceptance/F-0002.md
- Verification:
  - Accepted: no
  - Accepted at: 
- Implementation:
  - State: none
  - Code: `src/cache/manager.py`
- Tests:
  - Test strategy: unit + integration
  - Unit: todo
  - Integration: todo
  - Acceptance: todo
  - Perf/realtime: todo (measure cache hit rate)
- Technical debt: none
- Lessons/caveats:
  - SQLite for reliability
  - 5-minute TTL hardcoded initially, configurable later
- Notes:
  - Test both hit and miss scenarios
  - Test TTL expiration
  - Handle concurrent access gracefully

---

## F-0003: Current Weather Display
- Parent: none
- Dependencies: F-0001 (API client), F-0002 (caching)
- Complexity: M
- Status: shipped
- PRD: spec/PRD.md#requirements
- Requirements: R-0001, R-0005, R-0006
- NFRs: none
- Acceptance: spec/acceptance/F-0003.md
- Verification:
  - Accepted: no
  - Accepted at: 
- Implementation:
  - State: none
  - Code: `src/cli.py`, `src/formatter/display.py`, `src/models/weather.py`
- Tests:
  - Test strategy: unit + integration + e2e
  - Unit: todo
  - Integration: todo
  - Acceptance: todo
  - Perf/realtime: n/a
- Technical debt: none
- Lessons/caveats:
  - Use rich library for colored output
  - ASCII graphics should be readable in all terminal themes
- Notes:
  - Primary user-facing feature
  - Command: `weather <city>`
  - Display: temp, feels like, condition, humidity, wind

---

## F-0004: Next-Day Forecast
- Parent: none
- Dependencies: F-0001 (API client), F-0002 (caching), F-0003 (display patterns)
- Complexity: S
- Status: shipped
- PRD: spec/PRD.md#requirements
- Requirements: R-0002, R-0005, R-0006
- NFRs: none
- Acceptance: spec/acceptance/F-0004.md
- Verification:
  - Accepted: no
  - Accepted at: 
- Implementation:
  - State: none
  - Code: `src/cli.py`, `src/formatter/display.py`
- Tests:
  - Test strategy: unit + integration
  - Unit: todo
  - Integration: todo
  - Acceptance: todo
  - Perf/realtime: n/a
- Technical debt: none
- Lessons/caveats:
  - Reuse formatter patterns from F-0003
- Notes:
  - Command: `weather <city> --tomorrow` or similar
  - Display: date, temp range, condition, precipitation chance

---

## F-0005: 5-Day Forecast
- Parent: none
- Dependencies: F-0001 (API client), F-0002 (caching), F-0003 (display patterns)
- Complexity: S
- Status: shipped
- PRD: spec/PRD.md#requirements
- Requirements: R-0003, R-0005, R-0006
- NFRs: none
- Acceptance: spec/acceptance/F-0005.md
- Verification:
  - Accepted: no
  - Accepted at: 
- Implementation:
  - State: none
  - Code: `src/cli.py`, `src/formatter/display.py`
- Tests:
  - Test strategy: unit + integration
  - Unit: todo
  - Integration: todo
  - Acceptance: todo
  - Perf/realtime: n/a
- Technical debt: none
- Lessons/caveats:
  - Table or compact list format for 5 days
- Notes:
  - Command: `weather <city> --forecast` or `--days 5`
  - Display: 5-day summary with temps, conditions
