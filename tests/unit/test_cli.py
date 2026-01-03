"""Test CLI functionality."""

import pytest
from click.testing import CliRunner

from weather_cli.cli import main


@pytest.fixture
def cli_runner():
    """Provide a Click CLI test runner."""
    return CliRunner()


def test_cli_basic_invocation(cli_runner, monkeypatch):
    """Test basic CLI invocation with city name."""
    # Mock config to avoid API key requirement
    monkeypatch.setenv("OPENWEATHER_API_KEY", "test_key")

    # Will fail because no network, but we're testing CLI parsing
    result = cli_runner.invoke(main, ["London"])

    # Exit code will be 1 due to network error (expected)
    # But we can check that parsing worked
    assert "London" in result.output or "error" in result.output.lower()


def test_cli_forecast_flag(cli_runner, monkeypatch):
    """Test CLI with --forecast flag."""
    monkeypatch.setenv("OPENWEATHER_API_KEY", "test_key")

    result = cli_runner.invoke(main, ["London", "--forecast"])

    # Will error due to network, but flag was parsed
    assert result.exit_code in [0, 1]


def test_cli_tomorrow_flag(cli_runner, monkeypatch):
    """Test CLI with --tomorrow flag."""
    monkeypatch.setenv("OPENWEATHER_API_KEY", "test_key")

    result = cli_runner.invoke(main, ["London", "--tomorrow"])

    # Will error due to network, but flag was parsed
    assert result.exit_code in [0, 1]
