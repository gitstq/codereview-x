"""Tests for core review logic."""

import os
import tempfile
import pytest
from pathlib import Path
from codereview_x.reviewer import CodeReviewer
from codereview_x.config import Config


class TestCodeReviewer:
    """Test code reviewer functionality."""

    def test_init(self):
        """Test reviewer initialization."""
        config = Config()
        reviewer = CodeReviewer(config)
        assert reviewer.config is config
        assert reviewer.model is not None

    def test_review_file_not_found(self):
        """Test reviewing non-existent file."""
        reviewer = CodeReviewer()
        result = reviewer.review_file("/nonexistent/file.py")
        assert "Error" in result
        assert "not found" in result

    def test_review_directory_not_found(self):
        """Test reviewing non-existent directory."""
        reviewer = CodeReviewer()
        result = reviewer.review_directory("/nonexistent/dir")
        assert "error" in result

    def test_review_empty_string(self):
        """Test reviewing empty code string."""
        reviewer = CodeReviewer()
        result = reviewer.review_string("")
        assert "Error" in result
        assert "Empty" in result

    def test_detect_language(self):
        """Test language detection from file extension."""
        reviewer = CodeReviewer()
        assert reviewer.detect_language("test.py") == "python"
        assert reviewer.detect_language("test.js") == "javascript"
        assert reviewer.detect_language("test.ts") == "typescript"
        assert reviewer.detect_language("test.java") == "java"
        assert reviewer.detect_language("test.go") == "go"
        assert reviewer.detect_language("test.rs") == "rust"
        assert reviewer.detect_language("test.unknown") == "unknown"

    def test_should_exclude(self):
        """Test file exclusion logic."""
        reviewer = CodeReviewer()
        patterns = ["node_modules/", "*.min.js", "__pycache__/"]

        assert reviewer._should_exclude("node_modules/package.json", patterns)
        assert reviewer._should_exclude("script.min.js", patterns)
        assert reviewer._should_exclude("__pycache__/cache.pyc", patterns)
        assert not reviewer._should_exclude("src/main.py", patterns)
        assert not reviewer._should_exclude("README.md", patterns)

    def test_get_supported_languages(self):
        """Test getting supported languages list."""
        reviewer = CodeReviewer()
        languages = reviewer.get_supported_languages()
        assert "python" in languages
        assert "javascript" in languages
        assert "typescript" in languages
        assert "java" in languages
        assert "go" in languages
        assert "rust" in languages
