"""Cache manager using SQLite."""

import json
import sqlite3
import time
from pathlib import Path
from typing import Any, Dict, Optional


class CacheManager:
    """Manage weather data caching with SQLite."""

    DEFAULT_CACHE_PATH = Path.home() / ".cache" / "weather-cli" / "cache.db"

    def __init__(self, db_path: Optional[Path] = None):
        """
        Initialize cache manager.

        Args:
            db_path: Path to SQLite database file
        """
        if db_path is None:
            db_path = self.DEFAULT_CACHE_PATH

        # Ensure directory exists
        db_path.parent.mkdir(parents=True, exist_ok=True)

        self.db_path = db_path
        self._init_database()

    def _init_database(self):
        """Initialize SQLite database schema."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS weather_cache (
                    key TEXT PRIMARY KEY,
                    data TEXT NOT NULL,
                    timestamp INTEGER NOT NULL,
                    expires_at INTEGER NOT NULL
                )
            """)
            conn.commit()

    def get(self, key: str) -> Optional[Dict[str, Any]]:
        """
        Get cached data by key.

        Args:
            key: Cache key

        Returns:
            Cached data dict or None if not found or expired
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT data, expires_at FROM weather_cache WHERE key = ?",
                (key,),
            )
            row = cursor.fetchone()

            if row is None:
                return None

            data_json, expires_at = row

            # Check if expired
            if time.time() > expires_at:
                # Remove expired entry
                conn.execute("DELETE FROM weather_cache WHERE key = ?", (key,))
                conn.commit()
                return None

            return json.loads(data_json)

    def set(self, key: str, data: Dict[str, Any], ttl: int):
        """
        Store data in cache.

        Args:
            key: Cache key
            data: Data to cache
            ttl: Time-to-live in seconds
        """
        now = int(time.time())
        expires_at = now + ttl
        data_json = json.dumps(data)

        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO weather_cache (key, data, timestamp, expires_at)
                VALUES (?, ?, ?, ?)
                """,
                (key, data_json, now, expires_at),
            )
            conn.commit()

    def clear(self):
        """Clear all cache entries."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM weather_cache")
            conn.commit()

    def remove_expired(self):
        """Remove all expired entries from cache."""
        now = int(time.time())
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("DELETE FROM weather_cache WHERE expires_at < ?", (now,))
            conn.commit()
