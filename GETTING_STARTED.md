# Getting Started with Weather CLI

## ✅ Project Initialization Complete!

Your weather CLI project is fully initialized with the **Core + Product Management** profile.

## 📁 What Was Created

### Core Documents
- ✅ [STACK.md](STACK.md) - Tech stack and tooling (Python 3.12, Click, pytest, uv)
- ✅ [PRODUCT.md](PRODUCT.md) - Product overview and capabilities
- ✅ [CONTEXT_PACK.md](CONTEXT_PACK.md) - Architecture and quick start guide
- ✅ [STATUS.md](STATUS.md) - Current project status and roadmap
- ✅ [JOURNAL.md](JOURNAL.md) - Session-by-session progress log

### Specifications
- ✅ [spec/PRD.md](spec/PRD.md) - Product requirements (R-0001 to R-0009)
- ✅ [spec/TECH_SPEC.md](spec/TECH_SPEC.md) - Technical architecture and design
- ✅ [spec/FEATURES.md](spec/FEATURES.md) - Feature registry (F-0001 to F-0005)
- ✅ `spec/acceptance/` - Acceptance criteria (to be created per feature)
- ✅ `spec/adr/` - Architecture decision records (to be created as needed)

### Project Structure
- ✅ `src/weather_cli/` - Application source code
- ✅ `tests/unit/` - Unit tests
- ✅ `tests/integration/` - Integration tests
- ✅ `pyproject.toml` - Python project configuration
- ✅ `quality_checks.sh` - Quality validation script
- ✅ `README.md` - User-facing documentation

## 🚀 Next Steps

### 1. Install Dependencies
```bash
# Install uv if you haven't already
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install project dependencies
uv sync --all-extras
```

### 2. Verify Installation
```bash
# Run initial tests (should pass)
uv run pytest

# Run quality checks (will fail until more code is added)
bash quality_checks.sh --pre-commit
```

### 3. Start Development (TDD Approach)

The project uses **100% TDD**. Always write tests first!

#### Recommended First Feature: F-0001 (API Client)

1. **Review the spec:**
   - Read [spec/FEATURES.md](spec/FEATURES.md) - F-0001 details
   - Read [spec/TECH_SPEC.md](spec/TECH_SPEC.md) - Architecture section

2. **Create acceptance criteria:**
   ```bash
   # Create spec/acceptance/F-0001.md with specific acceptance tests
   ```

3. **Write tests first:**
   ```bash
   # Create tests/unit/test_config.py - configuration tests
   # Create tests/unit/test_api_client.py - API client tests
   ```

4. **Run tests (they should fail - RED):**
   ```bash
   uv run pytest tests/unit/test_config.py -v
   ```

5. **Implement minimal code to pass tests (GREEN):**
   ```bash
   # Create src/weather_cli/config/
   # Create src/weather_cli/api/
   ```

6. **Refactor and improve:**
   - Clean up code
   - Add docstrings
   - Run quality checks

7. **Update documentation:**
   - Update STATUS.md with progress
   - Update JOURNAL.md with session notes
   - Mark F-0001 as in_progress in FEATURES.md

## 📋 Feature Priority Order

1. **F-0001**: API Client with Configuration (foundation)
2. **F-0002**: Caching Layer (performance)
3. **F-0003**: Current Weather Display (MVP)
4. **F-0004**: Next-Day Forecast
5. **F-0005**: 5-Day Forecast

## 🔑 Get Your API Key

1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get your free API key (60 calls/min)
3. Store it securely (never in code!):
   - Environment: `export OPENWEATHER_API_KEY=your_key`
   - Or config file: `~/.config/weather-cli/config.json`

## 📚 Key Documentation

- **Development workflow**: [.agentic/workflows/tdd_mode.md](.agentic/workflows/tdd_mode.md)
- **Git workflow**: [.agentic/workflows/git_workflow.md](.agentic/workflows/git_workflow.md)
- **Definition of Done**: [.agentic/workflows/definition_of_done.md](.agentic/workflows/definition_of_done.md)
- **Agent operating guidelines**: [.agentic/agents/shared/agent_operating_guidelines.md](.agentic/agents/shared/agent_operating_guidelines.md)

## 💡 Tips for Agents

When working on this project:
- Always check [STATUS.md](STATUS.md) for current focus
- Read [CONTEXT_PACK.md](CONTEXT_PACK.md) for quick architecture overview
- Consult [spec/FEATURES.md](spec/FEATURES.md) for feature details
- Update [JOURNAL.md](JOURNAL.md) after significant work
- Run tests before and after changes: `uv run pytest`
- Run quality checks: `bash quality_checks.sh --pre-commit`

## 🎯 Quality Standards

- ✅ 100% TDD: Tests written first
- ✅ >90% code coverage
- ✅ Ruff linting and formatting
- ✅ Type hints with pydantic
- ✅ Clear error messages
- ✅ Security: No hardcoded secrets

## 🐛 Troubleshooting

If you encounter issues:
1. Check [HUMAN_NEEDED.md](HUMAN_NEEDED.md) for known blockers
2. Verify uv installation: `uv --version`
3. Ensure Python 3.12+: `python --version`
4. Clear cache: `rm -rf .pytest_cache __pycache__`

---

**Happy coding! 🌦️**
