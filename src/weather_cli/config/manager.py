"""Configuration management for weather CLI."""

import json
from pathlib import Path
from typing import Optional

from pydantic import BaseModel, Field


class Config(BaseModel):
    """Configuration model."""

    api_key: str = Field(default="", description="API key (not required for Open-Meteo)")
    cache_ttl: int = Field(default=300, description="Cache TTL in seconds")
    api_base_url: str = Field(
        default="https://api.open-meteo.com/v1",
        description="Open-Meteo API base URL",
    )


class ConfigManager:
    """Manage configuration loading from file or environment."""

    DEFAULT_CONFIG_PATH = Path.home() / ".config" / "weather-cli" / "config.json"

    @classmethod
    def load(cls, config_path: Optional[Path] = None) -> Config:
        """
        Load configuration from environment or file.

        Open-Meteo doesn't require an API key, so this returns defaults if no config exists.

        Args:
            config_path: Optional path to config file

        Returns:
            Config object

        Raises:
            ValueError: If config file is invalid
        """
        # Try config file for custom settings
        if config_path is None:
            config_path = cls.DEFAULT_CONFIG_PATH

        if config_path.exists():
            try:
                config_data = json.loads(config_path.read_text())
                return Config(**config_data)
            except json.JSONDecodeError as e:
                raise ValueError(f"Invalid config file at {config_path}: {e}")
            except Exception as e:
                raise ValueError(f"Error loading config from {config_path}: {e}")

        # Return default config (no API key needed for Open-Meteo)
        return Config()
