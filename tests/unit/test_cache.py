"""Test cache manager."""

import time

import pytest

from weather_cli.cache.manager import CacheManager


@pytest.fixture
def temp_cache_db(tmp_path):
    """Provide temporary cache database path."""
    return tmp_path / "test_cache.db"


@pytest.fixture
def cache_manager(temp_cache_db):
    """Provide CacheManager instance with temporary database."""
    return CacheManager(db_path=temp_cache_db)


class TestCacheManager:
    """Test CacheManager."""

    def test_cache_init_creates_database(self, temp_cache_db):
        """Test that initializing cache creates database file."""
        CacheManager(db_path=temp_cache_db)
        assert temp_cache_db.exists()

    def test_cache_miss_returns_none(self, cache_manager):
        """Test that cache miss returns None."""
        result = cache_manager.get("nonexistent_key")
        assert result is None

    def test_cache_set_and_get(self, cache_manager):
        """Test setting and getting cached data."""
        data = {"city": "London", "temperature": 15.5}
        cache_manager.set("london:current", data, ttl=300)

        result = cache_manager.get("london:current")
        assert result == data
        assert result["city"] == "London"

    def test_cache_expiration(self, cache_manager):
        """Test that cache entries expire after TTL."""
        data = {"city": "Paris", "temperature": 18.0}
        cache_manager.set("paris:current", data, ttl=1)  # 1 second TTL

        # Should be available immediately
        result = cache_manager.get("paris:current")
        assert result == data

        # Wait for expiration
        time.sleep(1.1)

        # Should be expired now
        result = cache_manager.get("paris:current")
        assert result is None

    def test_cache_overwrites_existing_key(self, cache_manager):
        """Test that setting same key twice overwrites."""
        cache_manager.set("city:data", {"temp": 15.0}, ttl=300)
        cache_manager.set("city:data", {"temp": 20.0}, ttl=300)

        result = cache_manager.get("city:data")
        assert result["temp"] == 20.0

    def test_cache_handles_complex_data(self, cache_manager):
        """Test caching complex nested data structures."""
        complex_data = {
            "city": "Berlin",
            "forecasts": [
                {"date": "2026-01-04", "temp": 12.5},
                {"date": "2026-01-05", "temp": 14.0},
            ],
            "metadata": {"cached_at": "2026-01-03T12:00:00"},
        }
        cache_manager.set("berlin:forecast", complex_data, ttl=300)

        result = cache_manager.get("berlin:forecast")
        assert result == complex_data
        assert len(result["forecasts"]) == 2

    def test_cache_clear(self, cache_manager):
        """Test clearing all cache entries."""
        cache_manager.set("key1", {"data": 1}, ttl=300)
        cache_manager.set("key2", {"data": 2}, ttl=300)

        cache_manager.clear()

        assert cache_manager.get("key1") is None
        assert cache_manager.get("key2") is None

    def test_cache_remove_expired_entries(self, cache_manager):
        """Test removing expired entries from cache."""
        cache_manager.set("expired", {"data": "old"}, ttl=1)
        cache_manager.set("valid", {"data": "new"}, ttl=300)

        time.sleep(1.1)

        # Trigger cleanup
        cache_manager.remove_expired()

        assert cache_manager.get("expired") is None
        assert cache_manager.get("valid") is not None

    def test_default_cache_location(self):
        """Test that default cache location is created."""
        cache = CacheManager()
        # Should create cache in default location without errors
        cache.set("test", {"data": "test"}, ttl=10)
        assert cache.get("test") == {"data": "test"}
        cache.clear()  # Cleanup

    def test_cache_key_normalization(self, cache_manager):
        """Test that cache keys are properly normalized."""
        # Test with various key formats
        cache_manager.set("London:current", {"temp": 15}, ttl=300)
        cache_manager.set("london:current", {"temp": 16}, ttl=300)

        # These are different keys (case-sensitive)
        result1 = cache_manager.get("London:current")
        result2 = cache_manager.get("london:current")

        assert result1["temp"] == 15
        assert result2["temp"] == 16
