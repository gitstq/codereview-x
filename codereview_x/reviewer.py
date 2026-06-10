"""Core review logic for CodeReview-X."""

import os
import re
import subprocess
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
from fnmatch import fnmatch

from .models import ModelFactory
from .config import Config


class CodeReviewer:
    """Main code reviewer class."""

    def __init__(self, config: Optional[Config] = None):
        self.config = config or Config()
        self._init_model()

    def _init_model(self) -> None:
        """Initialize AI model."""
        provider = self.config.get("model.provider", "openai")
        model_config = self.config.get("model", {})
        self.model = ModelFactory.create(provider, model_config)

    def review_file(self, file_path: str) -> str:
        """Review a single file."""
        path = Path(file_path)
        if not path.exists():
            return f"Error: File not found: {file_path}"

        if not path.is_file():
            return f"Error: Not a file: {file_path}"

        # Check file size
        max_size = self.config.get("review.max_file_size_kb", 500) * 1024
        if path.stat().st_size > max_size:
            return f"Error: File too large ({path.stat().st_size / 1024:.1f} KB > {max_size / 1024:.1f} KB limit)"

        # Read file content
        try:
            with open(path, "r", encoding="utf-8") as f:
                code = f.read()
        except UnicodeDecodeError:
            return f"Error: Cannot read file (binary or non-UTF-8): {file_path}"

        if not code.strip():
            return f"Error: File is empty: {file_path}"

        # Get language
        language = self.config.get("review.language", "zh")

        # Review
        return self.model.review(code, language)

    def review_directory(
        self,
        dir_path: str,
        recursive: bool = True,
        file_patterns: Optional[List[str]] = None,
    ) -> Dict[str, str]:
        """Review all files in a directory."""
        path = Path(dir_path)
        if not path.exists():
            return {"error": f"Directory not found: {dir_path}"}

        if not path.is_dir():
            return {"error": f"Not a directory: {dir_path}"}

        exclude_patterns = self.config.get("review.exclude_patterns", [])
        results = {}

        # Collect files
        if recursive:
            files = list(path.rglob("*"))
        else:
            files = list(path.iterdir())

        for file_path in files:
            if not file_path.is_file():
                continue

            # Check exclude patterns
            rel_path = str(file_path.relative_to(path))
            if self._should_exclude(rel_path, exclude_patterns):
                continue

            # Check file patterns
            if file_patterns and not any(
                fnmatch(file_path.name, pattern) for pattern in file_patterns
            ):
                continue

            # Review file
            result = self.review_file(str(file_path))
            results[str(file_path)] = result

        return results

    def review_git_diff(
        self,
        repo_path: str = ".",
        target: Optional[str] = None,
        source: Optional[str] = None,
    ) -> str:
        """Review git diff."""
        try:
            # Build git diff command
            cmd = ["git", "-C", repo_path, "diff"]
            if source and target:
                cmd.extend([source, target])
            elif target:
                cmd.append(target)

            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30,
            )

            if result.returncode != 0:
                return f"Error getting git diff: {result.stderr}"

            diff = result.stdout
            if not diff.strip():
                return "No changes found in git diff."

            # Review the diff
            language = self.config.get("review.language", "zh")
            return self.model.review(diff, language)

        except subprocess.TimeoutExpired:
            return "Error: Git diff command timed out."
        except FileNotFoundError:
            return "Error: Git not found. Please install Git."
        except Exception as e:
            return f"Error reviewing git diff: {str(e)}"

    def review_string(self, code: str) -> str:
        """Review a code string directly."""
        if not code.strip():
            return "Error: Empty code provided."

        language = self.config.get("review.language", "zh")
        return self.model.review(code, language)

    def _should_exclude(self, file_path: str, patterns: List[str]) -> bool:
        """Check if file should be excluded."""
        for pattern in patterns:
            if fnmatch(file_path, pattern) or fnmatch(os.path.basename(file_path), pattern):
                return True
            # Check if any parent directory matches
            parts = Path(file_path).parts
            for part in parts:
                if fnmatch(part + "/", pattern) or fnmatch(part, pattern):
                    return True
        return False

    def get_supported_languages(self) -> List[str]:
        """Get list of supported programming languages for detection."""
        return [
            "python", "javascript", "typescript", "java", "cpp", "c",
            "go", "rust", "ruby", "php", "swift", "kotlin", "scala",
            "html", "css", "sql", "shell", "yaml", "json", "xml",
        ]

    def detect_language(self, file_path: str) -> str:
        """Detect programming language from file extension."""
        ext = Path(file_path).suffix.lower()
        mapping = {
            ".py": "python",
            ".js": "javascript",
            ".ts": "typescript",
            ".java": "java",
            ".cpp": "cpp",
            ".c": "c",
            ".go": "go",
            ".rs": "rust",
            ".rb": "ruby",
            ".php": "php",
            ".swift": "swift",
            ".kt": "kotlin",
            ".scala": "scala",
            ".html": "html",
            ".css": "css",
            ".sql": "sql",
            ".sh": "shell",
            ".yml": "yaml",
            ".yaml": "yaml",
            ".json": "json",
            ".xml": "xml",
        }
        return mapping.get(ext, "unknown")
