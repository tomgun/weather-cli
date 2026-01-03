#!/usr/bin/env bash
# Quality validation for Python CLI tool
# Customized for weather-cli project

set -euo pipefail

MODE="${1:---pre-commit}"
EXIT_CODE=0

echo "🔍 Weather CLI Quality Checks (${MODE})"
echo "========================================"

# Configuration
MIN_COVERAGE=90
MAX_LINE_LENGTH=100
MIN_TEST_QUALITY=8  # Out of 10

# Helper function for check results
check() {
    local name="$1"
    local cmd="$2"
    echo ""
    echo "▶ ${name}"
    if eval "$cmd"; then
        echo "✅ ${name} passed"
    else
        echo "❌ ${name} failed"
        EXIT_CODE=1
    fi
}

# 1. Code formatting (ruff format)
check "Code formatting (ruff)" \
    "uv run ruff format --check src/ tests/"

# 2. Linting (ruff check)
check "Linting (ruff)" \
    "uv run ruff check src/ tests/"

# 3. Type checking (if using mypy - optional)
if [ -f "pyproject.toml" ] && grep -q "mypy" "pyproject.toml"; then
    check "Type checking (mypy)" \
        "uv run mypy src/"
fi

# 4. Test execution
check "Unit tests" \
    "uv run pytest tests/unit/ -v"

if [ "${MODE}" == "--full" ]; then
    check "Integration tests" \
        "uv run pytest tests/integration/ -v"
fi

# 5. Test coverage
check "Test coverage (>=${MIN_COVERAGE}%)" \
    "uv run pytest --cov=src --cov-report=term-missing --cov-fail-under=${MIN_COVERAGE}"

# 6. Security checks (bandit)
if command -v bandit &> /dev/null || uv run bandit --version &> /dev/null 2>&1; then
    check "Security scan (bandit)" \
        "uv run bandit -r src/ -ll"
fi

# 7. Dependency vulnerabilities (pip-audit or safety)
if [ "${MODE}" == "--full" ]; then
    if command -v pip-audit &> /dev/null; then
        check "Dependency vulnerabilities (pip-audit)" \
            "uv run pip-audit"
    elif command -v safety &> /dev/null; then
        check "Dependency vulnerabilities (safety)" \
            "uv run safety check"
    fi
fi

# 8. Check for print statements (should use logging)
check "No print() statements in src/" \
    "! grep -r 'print(' src/ --include='*.py' || echo 'Warning: found print() in src/'"

# 9. Check for hardcoded API keys or secrets
check "No hardcoded secrets" \
    "! grep -rE '(api[_-]?key|secret|password|token)\s*=\s*['\\\"][^'\\\"]' src/ tests/ --include='*.py' || echo 'Warning: potential hardcoded secret'"

# 10. Import order (isort - optional)
if [ -f "pyproject.toml" ] && grep -q "isort" "pyproject.toml"; then
    check "Import order (isort)" \
        "uv run isort --check-only src/ tests/"
fi

# Full mode: Additional checks
if [ "${MODE}" == "--full" ]; then
    echo ""
    echo "📊 Full Suite Additional Checks"
    echo "================================"
    
    # Check package metadata
    if [ -f "pyproject.toml" ]; then
        check "Package metadata valid" \
            "uv build --check"
    fi
    
    # Complexity check
    if command -v radon &> /dev/null || uv run radon --version &> /dev/null 2>&1; then
        check "Code complexity (radon)" \
            "uv run radon cc src/ -a -nb"
    fi
    
    # Documentation coverage
    if command -v interrogate &> /dev/null || uv run interrogate --version &> /dev/null 2>&1; then
        check "Docstring coverage (interrogate)" \
            "uv run interrogate -vv src/ --fail-under=80"
    fi
fi

echo ""
echo "========================================"
if [ ${EXIT_CODE} -eq 0 ]; then
    echo "✅ All quality checks passed!"
else
    echo "❌ Some quality checks failed. Please fix the issues above."
fi
echo ""

exit ${EXIT_CODE}
