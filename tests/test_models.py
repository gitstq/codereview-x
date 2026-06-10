"""Tests for AI model interfaces."""

import pytest
from codereview_x.models import (
    BaseModel,
    OpenAIModel,
    ClaudeModel,
    GLMModel,
    DeepSeekModel,
    OllamaModel,
    ModelFactory,
)


class TestModelFactory:
    """Test model factory."""

    def test_list_providers(self):
        """Test listing supported providers."""
        providers = ModelFactory.list_providers()
        assert "openai" in providers
        assert "claude" in providers
        assert "glm" in providers
        assert "deepseek" in providers
        assert "ollama" in providers

    def test_create_openai(self):
        """Test creating OpenAI model."""
        config = {"api_key": "test", "model_name": "gpt-4"}
        model = ModelFactory.create("openai", config)
        assert isinstance(model, OpenAIModel)

    def test_create_claude(self):
        """Test creating Claude model."""
        config = {"api_key": "test", "model_name": "claude-3"}
        model = ModelFactory.create("claude", config)
        assert isinstance(model, ClaudeModel)

    def test_create_glm(self):
        """Test creating GLM model."""
        config = {"api_key": "test", "model_name": "glm-4"}
        model = ModelFactory.create("glm", config)
        assert isinstance(model, GLMModel)

    def test_create_deepseek(self):
        """Test creating DeepSeek model."""
        config = {"api_key": "test", "model_name": "deepseek-chat"}
        model = ModelFactory.create("deepseek", config)
        assert isinstance(model, DeepSeekModel)

    def test_create_ollama(self):
        """Test creating Ollama model."""
        config = {"model_name": "llama2"}
        model = ModelFactory.create("ollama", config)
        assert isinstance(model, OllamaModel)

    def test_create_invalid_provider(self):
        """Test creating model with invalid provider."""
        with pytest.raises(ValueError):
            ModelFactory.create("invalid", {})

    def test_create_case_insensitive(self):
        """Test provider name is case insensitive."""
        config = {"api_key": "test"}
        model = ModelFactory.create("OPENAI", config)
        assert isinstance(model, OpenAIModel)


class TestBaseModel:
    """Test base model functionality."""

    def test_build_prompt_zh(self):
        """Test building Chinese prompt."""
        config = {"api_key": "test"}
        model = OpenAIModel(config)
        prompt = model._build_prompt("print('hello')", "zh")
        assert "审查摘要" in prompt
        assert "严重问题" in prompt
        assert "代码评分" in prompt

    def test_build_prompt_en(self):
        """Test building English prompt."""
        config = {"api_key": "test"}
        model = OpenAIModel(config)
        prompt = model._build_prompt("print('hello')", "en")
        assert "Review Summary" in prompt
        assert "Critical" in prompt
        assert "Code Score" in prompt

    def test_default_api_base(self):
        """Test default API base URLs."""
        openai = OpenAIModel({"api_key": "test"})
        assert openai.api_base == "https://api.openai.com/v1"

        claude = ClaudeModel({"api_key": "test"})
        assert claude.api_base == "https://api.anthropic.com"

        glm = GLMModel({"api_key": "test"})
        assert glm.api_base == "https://open.bigmodel.cn/api/paas/v4"

        deepseek = DeepSeekModel({"api_key": "test"})
        assert deepseek.api_base == "https://api.deepseek.com"

        ollama = OllamaModel({"api_key": "test"})
        assert ollama.api_base == "http://localhost:11434"
