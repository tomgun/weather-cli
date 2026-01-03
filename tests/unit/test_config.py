"""Test configuration management."""

import json
from pathlib import Path

import pytest

from weather_cli.config.manager import Config, ConfigManager


class TestConfig:
    """Test Config model."""

    def test_config_with_defaults(self):
        """Test config with default values (no API key needed)."""
        config = Config()
        assert config.api_key == ""
        assert config.cache_ttl == 300  # Default 5 minutes
        assert "open-meteo.com" in config.api_base_url

    def test_config_custom_ttl(self):
        """Test custom cache TTL."""
        config = Config(cache_ttl=600)
        assert config.cache_ttl == 600


class TestConfigManager:
    """Test ConfigManager."""

    def test_load_default_config(self, tmp_path):
        """Test loading default config when no file exists."""
        config = ConfigManager.load(config_path=tmp_path / "nonexistent.json")

        assert config.api_key == ""
        assert config.cache_ttl == 300

    def test_load_from_file(self, tmp_path):
        """Test loading config from file."""
        config_file = tmp_path / "config.json"
        config_data = {"cache_ttl": 600}
        config_file.write_text(json.dumps(config_data))

        config = ConfigManager.load(config_path=config_file)

        assert config.cache_ttl == 600

    def test_load_custom_url_from_file(self, tmp_path):
        """Test loading custom API URL from file."""
        config_file = tmp_path / "config.json"
        config_data = {"api_base_url": "https://custom.api.com"}
        config_file.write_text(json.dumps(config_data))

        config = ConfigManager.load(config_path=config_file)

        assert config.api_base_url == "https://custom.api.com"

    def test_invalid_json_raises_error(self, tmp_path):
        """Test that invalid JSON file raises error."""
        config_file = tmp_path / "config.json"
        config_file.write_text("not valid json{")

        with pytest.raises(ValueError, match="Invalid config file"):
            ConfigManager.load(config_path=config_file)

    def test_default_config_path(self):
        """Test that default config path is correct."""
        expected = Path.home() / ".config" / "weather-cli" / "config.json"
        assert expected == ConfigManager.DEFAULT_CONFIG_PATH
