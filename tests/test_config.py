"""Tests for configuration management."""

import os
import tempfile
import pytest
from codereview_x.config import Config, DEFAULT_CONFIG


class TestConfig:
    """Test configuration management."""

    def test_default_config(self):
        """Test default configuration."""
        config = Config()
        assert config.get("model.provider") == "openai"
        assert config.get("model.model_name") == "gpt-4o-mini"
        assert config.get("review.language") == "zh"
        assert config.get("output.format") == "markdown"

    def test_get_nested_key(self):
        """Test getting nested configuration values."""
        config = Config()
        assert config.get("model.temperature") == 0.3
        assert config.get("review.max_file_size_kb") == 500

    def test_get_missing_key(self):
        """Test getting missing key returns default."""
        config = Config()
        assert config.get("nonexistent.key", "default") == "default"
        assert config.get("nonexistent") is None

    def test_set_value(self):
        """Test setting configuration values."""
        config = Config()
        config.set("model.provider", "deepseek")
        assert config.get("model.provider") == "deepseek"

    def test_load_from_file(self):
        """Test loading configuration from file."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".yml", delete=False) as f:
            f.write("model:\n  provider: glm\n  api_key: test-key\n")
            temp_path = f.name

        try:
            config = Config(temp_path)
            assert config.get("model.provider") == "glm"
            assert config.get("model.api_key") == "test-key"
            assert config.get("model.model_name") == "gpt-4o-mini"  # default preserved
        finally:
            os.unlink(temp_path)

    def test_save_config(self):
        """Test saving configuration to file."""
        config = Config()
        config.set("model.provider", "claude")

        with tempfile.NamedTemporaryFile(mode="w", suffix=".yml", delete=False) as f:
            temp_path = f.name

        try:
            config.save(temp_path)
            loaded = Config(temp_path)
            assert loaded.get("model.provider") == "claude"
        finally:
            os.unlink(temp_path)

    def test_to_dict(self):
        """Test converting configuration to dictionary."""
        config = Config()
        config_dict = config.to_dict()
        assert isinstance(config_dict, dict)
        assert "model" in config_dict
        assert "review" in config_dict
