"""AI model interfaces for CodeReview-X."""

import os
import json
import requests
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional, Generator


class BaseModel(ABC):
    """Base class for AI models."""

    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.api_key = config.get("api_key", "")
        self.api_base = config.get("api_base", "")
        self.model_name = config.get("model_name", "")
        self.temperature = config.get("temperature", 0.3)
        self.max_tokens = config.get("max_tokens", 4096)

    @abstractmethod
    def review(self, code: str, language: str = "zh") -> str:
        """Review code and return feedback."""
        pass

    def _build_prompt(self, code: str, language: str = "zh") -> str:
        """Build review prompt."""
        if language == "zh":
            return f"""请对以下代码进行审查，从代码质量、安全性、性能、可读性和最佳实践等方面进行分析。

请按以下格式输出审查结果：

## 审查摘要
[简要总结代码的整体质量]

## 发现的问题

### 🔴 严重问题
[列出严重问题]

### 🟡 警告
[列出警告]

### 🟢 建议
[列出改进建议]

## 代码评分
[1-10分评分及理由]

## 改进后的代码示例
[提供改进后的代码示例]

---

待审查代码：

```{code}```
"""
        else:
            return f"""Please review the following code from aspects of code quality, security, performance, readability, and best practices.

Please output the review result in the following format:

## Review Summary
[Brief summary of overall code quality]

## Issues Found

### 🔴 Critical
[List critical issues]

### 🟡 Warnings
[List warnings]

### 🟢 Suggestions
[List improvement suggestions]

## Code Score
[1-10 score with reasoning]

## Improved Code Example
[Provide improved code example]

---

Code to review:

```{code}```
"""


class OpenAIModel(BaseModel):
    """OpenAI GPT model."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        if not self.api_base:
            self.api_base = "https://api.openai.com/v1"

    def review(self, code: str, language: str = "zh") -> str:
        """Review code using OpenAI API."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model_name,
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert code reviewer with deep knowledge of software engineering best practices.",
                },
                {"role": "user", "content": self._build_prompt(code, language)},
            ],
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

        try:
            response = requests.post(
                f"{self.api_base}/chat/completions",
                headers=headers,
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            return f"Error calling OpenAI API: {str(e)}"
        except (KeyError, IndexError) as e:
            return f"Error parsing OpenAI response: {str(e)}"


class ClaudeModel(BaseModel):
    """Anthropic Claude model."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        if not self.api_base:
            self.api_base = "https://api.anthropic.com"

    def review(self, code: str, language: str = "zh") -> str:
        """Review code using Claude API."""
        headers = {
            "x-api-key": self.api_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01",
        }

        payload = {
            "model": self.model_name,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "messages": [
                {
                    "role": "user",
                    "content": self._build_prompt(code, language),
                }
            ],
        }

        try:
            response = requests.post(
                f"{self.api_base}/v1/messages",
                headers=headers,
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
            data = response.json()
            return data["content"][0]["text"]
        except requests.exceptions.RequestException as e:
            return f"Error calling Claude API: {str(e)}"
        except (KeyError, IndexError) as e:
            return f"Error parsing Claude response: {str(e)}"


class GLMModel(BaseModel):
    """Zhipu AI GLM model."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        if not self.api_base:
            self.api_base = "https://open.bigmodel.cn/api/paas/v4"

    def review(self, code: str, language: str = "zh") -> str:
        """Review code using GLM API."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model_name,
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert code reviewer with deep knowledge of software engineering best practices.",
                },
                {"role": "user", "content": self._build_prompt(code, language)},
            ],
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

        try:
            response = requests.post(
                f"{self.api_base}/chat/completions",
                headers=headers,
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            return f"Error calling GLM API: {str(e)}"
        except (KeyError, IndexError) as e:
            return f"Error parsing GLM response: {str(e)}"


class DeepSeekModel(BaseModel):
    """DeepSeek model."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        if not self.api_base:
            self.api_base = "https://api.deepseek.com"

    def review(self, code: str, language: str = "zh") -> str:
        """Review code using DeepSeek API."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model_name,
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert code reviewer with deep knowledge of software engineering best practices.",
                },
                {"role": "user", "content": self._build_prompt(code, language)},
            ],
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }

        try:
            response = requests.post(
                f"{self.api_base}/chat/completions",
                headers=headers,
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            return f"Error calling DeepSeek API: {str(e)}"
        except (KeyError, IndexError) as e:
            return f"Error parsing DeepSeek response: {str(e)}"


class OllamaModel(BaseModel):
    """Ollama local model."""

    def __init__(self, config: Dict[str, Any]):
        super().__init__(config)
        if not self.api_base:
            self.api_base = "http://localhost:11434"

    def review(self, code: str, language: str = "zh") -> str:
        """Review code using Ollama API."""
        headers = {
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model_name,
            "prompt": self._build_prompt(code, language),
            "stream": False,
            "options": {
                "temperature": self.temperature,
            },
        }

        try:
            response = requests.post(
                f"{self.api_base}/api/generate",
                headers=headers,
                json=payload,
                timeout=300,
            )
            response.raise_for_status()
            data = response.json()
            return data.get("response", "No response from Ollama")
        except requests.exceptions.RequestException as e:
            return f"Error calling Ollama API: {str(e)}"


class ModelFactory:
    """Factory for creating model instances."""

    _models = {
        "openai": OpenAIModel,
        "claude": ClaudeModel,
        "glm": GLMModel,
        "deepseek": DeepSeekModel,
        "ollama": OllamaModel,
    }

    @classmethod
    def create(cls, provider: str, config: Dict[str, Any]) -> BaseModel:
        """Create a model instance."""
        provider = provider.lower()
        if provider not in cls._models:
            raise ValueError(
                f"Unsupported model provider: {provider}. "
                f"Supported: {', '.join(cls._models.keys())}"
            )
        return cls._models[provider](config)

    @classmethod
    def list_providers(cls) -> List[str]:
        """List supported providers."""
        return list(cls._models.keys())
