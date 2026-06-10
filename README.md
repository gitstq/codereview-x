<div align="center">

# CodeReview-X

[![CI](https://github.com/gitstq/codereview-x/actions/workflows/ci.yml/badge.svg)](https://github.com/gitstq/codereview-x/actions)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI](https://img.shields.io/badge/pypi-v1.0.0-green)](https://pypi.org/project/codereview-x/)

**轻量级AI代码审查工具 | Lightweight AI Code Review Tool**

支持多模型 | 本地优先 | 中文优化

</div>

---

## 目录

- [English](#english)
- [简体中文](#简体中文)
- [繁體中文](#繁體中文)

---

<a name="english"></a>
## English

### Introduction

CodeReview-X is a lightweight AI-powered code review tool that supports multiple AI models including OpenAI, Claude, GLM, DeepSeek, and Ollama. It is designed with a local-first approach and optimized for Chinese developers.

### Features

- **Multi-Model Support**: OpenAI GPT, Claude, GLM, DeepSeek, Ollama
- **Multiple Review Modes**: Single file, directory, git diff, code string
- **Flexible Output**: Markdown, HTML, JSON formats
- **Bilingual Support**: Chinese and English
- **Local-First**: No code uploaded to cloud (with local models)
- **Customizable Rules**: Configure review rules via YAML
- **Lightweight**: Easy to install and use

### Quick Start

```bash
# Install
pip install codereview-x

# Configure API key
export OPENAI_API_KEY="your-api-key"

# Review a file
codereview-x file main.py

# Review a directory
codereview-x directory src/ --output review.md

# Review git diff
codereview-x diff --target main

# Review code string
codereview-x string "def hello(): print('world')"
```

### Configuration

Create `.codereview-x.yml`:

```yaml
model:
  provider: openai
  api_key: ${OPENAI_API_KEY}
  model_name: gpt-4o-mini

review:
  language: en
  rules:
    - code_quality
    - security
    - performance

output:
  format: markdown
```

### Supported Models

| Provider | Models | API Key Required |
|----------|--------|------------------|
| OpenAI | gpt-4o, gpt-4o-mini, gpt-4-turbo | Yes |
| Claude | claude-3-sonnet, claude-3-opus | Yes |
| GLM | glm-4, glm-4-flash | Yes |
| DeepSeek | deepseek-chat, deepseek-coder | Yes |
| Ollama | llama2, codellama, etc. | No |

### Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md).

### License

MIT License - see [LICENSE](LICENSE) file.

---

<a name="简体中文"></a>
## 简体中文

### 项目介绍

CodeReview-X 是一款轻量级AI代码审查工具，支持 OpenAI、Claude、GLM、DeepSeek、Ollama 等多种AI模型。采用本地优先设计，针对中文开发者优化。

### 核心特性

- **多模型支持**: OpenAI GPT、Claude、智谱GLM、DeepSeek、Ollama本地模型
- **多种审查模式**: 单文件、目录批量、Git差异、代码字符串
- **灵活输出**: 支持 Markdown、HTML、JSON 格式
- **中英双语**: 审查报告支持中文和英文
- **本地优先**: 使用本地模型时无需上传代码到云端
- **自定义规则**: 通过YAML配置文件自定义审查规则
- **轻量易用**: 安装简单，使用便捷

### 快速开始

```bash
# 安装
pip install codereview-x

# 配置API密钥
export OPENAI_API_KEY="your-api-key"

# 审查单个文件
codereview-x file main.py

# 审查整个目录
codereview-x directory src/ --output review.md

# 审查Git差异
codereview-x diff --target main

# 审查代码字符串
codereview-x string "def hello(): print('world')"
```

### 详细配置

创建 `.codereview-x.yml` 配置文件：

```yaml
model:
  # AI模型提供商: openai, claude, glm, deepseek, ollama
  provider: openai
  # API密钥
  api_key: ${OPENAI_API_KEY}
  # 模型名称
  model_name: gpt-4o-mini
  # 温度参数 (0.0 - 1.0)
  temperature: 0.3

review:
  # 审查语言: zh (中文) 或 en (英文)
  language: zh
  # 审查规则
  rules:
    - code_quality    # 代码质量
    - security        # 安全性
    - performance     # 性能
    - readability     # 可读性
    - best_practices  # 最佳实践
  # 排除的文件模式
  exclude_patterns:
    - "node_modules/"
    - "__pycache__/"
    - "*.min.js"

output:
  # 输出格式: markdown, html, json
  format: markdown
```

### 支持的模型

| 提供商 | 模型 | 需要API密钥 |
|--------|------|------------|
| OpenAI | gpt-4o, gpt-4o-mini, gpt-4-turbo | 是 |
| Claude | claude-3-sonnet, claude-3-opus | 是 |
| 智谱GLM | glm-4, glm-4-flash | 是 |
| DeepSeek | deepseek-chat, deepseek-coder | 是 |
| Ollama | llama2, codellama 等 | 否 |

### 设计思路

CodeReview-X 的设计遵循以下原则：

1. **模型无关性**: 通过抽象层支持任意AI模型，方便扩展
2. **配置驱动**: 所有行为可通过配置文件调整，无需修改代码
3. **开发者友好**: 命令行接口简洁直观，输出格式清晰易读
4. **隐私保护**: 支持本地模型，敏感代码无需上传

### 迭代规划

- [x] v1.0.0 基础功能：多模型支持、文件/目录/Git审查
- [ ] v1.1.0 增量功能：批量并发审查、审查历史记录
- [ ] v1.2.0 智能功能：自动修复建议、代码风格学习
- [ ] v2.0.0 生态功能：IDE插件、CI/CD集成、团队协作

### 打包与部署

```bash
# 本地安装
pip install -e .

# 构建分发包
make build

# 发布到PyPI
make publish
```

### 贡献指南

欢迎贡献代码！请遵循以下步骤：

1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

### 开源协议

本项目采用 MIT 协议开源 - 详见 [LICENSE](LICENSE) 文件。

---

<a name="繁體中文"></a>
## 繁體中文

### 專案介紹

CodeReview-X 是一款輕量級AI程式碼審查工具，支援 OpenAI、Claude、GLM、DeepSeek、Ollama 等多種AI模型。採用本地優先設計，針對中文開發者優化。

### 核心特性

- **多模型支援**: OpenAI GPT、Claude、智譜GLM、DeepSeek、Ollama本地模型
- **多種審查模式**: 單檔案、目錄批次、Git差異、程式碼字串
- **靈活輸出**: 支援 Markdown、HTML、JSON 格式
- **中英雙語**: 審查報告支援中文和英文
- **本地優先**: 使用本地模型時無需上傳程式碼到雲端
- **自定義規則**: 通過YAML設定檔自定義審查規則
- **輕量易用**: 安裝簡單，使用便捷

### 快速開始

```bash
# 安裝
pip install codereview-x

# 配置API金鑰
export OPENAI_API_KEY="your-api-key"

# 審查單個檔案
codereview-x file main.py

# 審查整個目錄
codereview-x directory src/ --output review.md

# 審查Git差異
codereview-x diff --target main

# 審查程式碼字串
codereview-x string "def hello(): print('world')"
```

### 詳細配置

創建 `.codereview-x.yml` 設定檔：

```yaml
model:
  provider: openai
  api_key: ${OPENAI_API_KEY}
  model_name: gpt-4o-mini

review:
  language: zh
  rules:
    - code_quality
    - security
    - performance

output:
  format: markdown
```

### 支援的模型

| 提供商 | 模型 | 需要API金鑰 |
|--------|------|------------|
| OpenAI | gpt-4o, gpt-4o-mini, gpt-4-turbo | 是 |
| Claude | claude-3-sonnet, claude-3-opus | 是 |
| 智譜GLM | glm-4, glm-4-flash | 是 |
| DeepSeek | deepseek-chat, deepseek-coder | 是 |
| Ollama | llama2, codellama 等 | 否 |

### 貢獻指南

歡迎貢獻程式碼！請遵循以下步驟：

1. Fork 本倉庫
2. 創建功能分支
3. 提交更改
4. 推送分支
5. 創建 Pull Request

### 開源協議

本專案採用 MIT 協議開源。

---

<div align="center">

Made with ❤️ by CodeReview-X Team

[Report Bug](https://github.com/gitstq/codereview-x/issues) · [Request Feature](https://github.com/gitstq/codereview-x/issues)

</div>
