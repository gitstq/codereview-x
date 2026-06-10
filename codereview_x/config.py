"""Configuration management for CodeReview-X."""

import os
import yaml
from typing import Dict, Any, Optional
from pathlib import Path


DEFAULT_CONFIG = {
    "model": {
        "provider": "openai",
        "api_key": "",
        "api_base": "",
        "model_name": "gpt-4o-mini",
        "temperature": 0.3,
        "max_tokens": 4096,
    },
    "review": {
        "language": "zh",
        "rules": [
            "code_quality",
            "security",
            "performance",
            "readability",
            "best_practices",
        ],
        "severity_levels": ["critical", "warning", "suggestion"],
        "max_file_size_kb": 500,
        "exclude_patterns": [
            "*.min.js",
            "*.min.css",
            "node_modules/",
            "__pycache__/",
            ".git/",
            "vendor/",
        ],
    },
    "output": {
        "format": "markdown",
        "save_path": "",
        "show_line_numbers": True,
    },
}


class Config:
    """Configuration manager."""

    def __init__(self, config_path: Optional[str] = None):
        self._config = self._load_config(config_path)

    def _load_config(self, config_path: Optional[str]) -> Dict[str, Any]:
        """Load configuration from file or use defaults."""
        config = DEFAULT_CONFIG.copy()

        # Try to load from specified path
        if config_path and os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                user_config = yaml.safe_load(f)
                if user_config:
                    config = self._merge_config(config, user_config)
            return config

        # Try to load from default locations
        default_paths = [
            ".codereview-x.yml",
            ".codereview-x.yaml",
            os.path.expanduser("~/.config/codereview-x/config.yml"),
        ]

        for path in default_paths:
            if os.path.exists(path):
                with open(path, "r", encoding="utf-8") as f:
                    user_config = yaml.safe_load(f)
                    if user_config:
                        config = self._merge_config(config, user_config)
                break

        return config

    def _merge_config(
        self, default: Dict[str, Any], override: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Recursively merge configuration dictionaries."""
        result = default.copy()
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = self._merge_config(result[key], value)
            else:
                result[key] = value
        return result

    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by dot-separated key."""
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value

    def set(self, key: str, value: Any) -> None:
        """Set configuration value by dot-separated key."""
        keys = key.split(".")
        config = self._config
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        config[keys[-1]] = value

    def to_dict(self) -> Dict[str, Any]:
        """Return configuration as dictionary."""
        return self._config.copy()

    def save(self, path: str) -> None:
        """Save configuration to file."""
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            yaml.dump(self._config, f, default_flow_style=False, allow_unicode=True)
