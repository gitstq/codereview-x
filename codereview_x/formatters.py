"""Output formatters for CodeReview-X."""

import json
import html
from typing import Dict, Any, List
from datetime import datetime


class BaseFormatter:
    """Base formatter class."""

    def format(self, results: Dict[str, Any]) -> str:
        raise NotImplementedError


class MarkdownFormatter(BaseFormatter):
    """Markdown formatter."""

    def format(self, results: Dict[str, Any]) -> str:
        lines = [
            "# CodeReview-X 审查报告",
            "",
            f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "---",
            "",
        ]

        if "error" in results:
            lines.extend(["## 错误", "", results["error"], ""])
            return "\n".join(lines)

        for file_path, review in results.items():
            lines.extend([
                f"## {file_path}",
                "",
                review,
                "",
                "---",
                "",
            ])

        return "\n".join(lines)


class HTMLFormatter(BaseFormatter):
    """HTML formatter."""

    def format(self, results: Dict[str, Any]) -> str:
        content = []

        if "error" in results:
            content.append(f"<div class='error'><h2>Error</h2><p>{html.escape(results['error'])}</p></div>")
        else:
            for file_path, review in results.items():
                # Convert markdown to basic HTML
                review_html = self._markdown_to_html(review)
                content.append(f"""
                <div class='file-review'>
                    <h2>{html.escape(file_path)}</h2>
                    <div class='review-content'>{review_html}</div>
                </div>
                """)

        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>CodeReview-X 审查报告</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 20px;
        }}
        .file-review {{
            background: white;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .review-content {{
            line-height: 1.6;
        }}
        .review-content h2 {{
            color: #333;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
        }}
        .review-content h3 {{
            color: #555;
        }}
        .review-content code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}
        .review-content pre {{
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        .error {{
            background: #fee;
            color: #c33;
            padding: 20px;
            border-radius: 8px;
        }}
    </style>
</head>
<body>
    <div class='header'>
        <h1>CodeReview-X 审查报告</h1>
        <p>生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    </div>
    {''.join(content)}
</body>
</html>
"""

    def _markdown_to_html(self, text: str) -> str:
        """Simple markdown to HTML conversion."""
        # Code blocks
        text = re.sub(
            r'```(\w+)?\n(.*?)```',
            r'<pre><code>\2</code></pre>',
            text,
            flags=re.DOTALL,
        )
        # Headers
        text = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', text, flags=re.MULTILINE)
        text = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', text, flags=re.MULTILINE)
        text = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', text, flags=re.MULTILINE)
        # Bold
        text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
        # Italic
        text = re.sub(r'\*(.*?)\*', r'<em>\1</em>', text)
        # Inline code
        text = re.sub(r'`(.*?)`', r'<code>\1</code>', text)
        # Paragraphs
        paragraphs = text.split('\n\n')
        text = '\n'.join(f'<p>{p}</p>' if not p.startswith('<') else p for p in paragraphs)
        return text


class JSONFormatter(BaseFormatter):
    """JSON formatter."""

    def format(self, results: Dict[str, Any]) -> str:
        output = {
            "tool": "CodeReview-X",
            "version": "1.0.0",
            "generated_at": datetime.now().isoformat(),
            "results": results,
        }
        return json.dumps(output, ensure_ascii=False, indent=2)


class FormatterFactory:
    """Factory for creating formatters."""

    _formatters = {
        "markdown": MarkdownFormatter,
        "html": HTMLFormatter,
        "json": JSONFormatter,
    }

    @classmethod
    def create(cls, format_type: str) -> BaseFormatter:
        """Create a formatter instance."""
        format_type = format_type.lower()
        if format_type not in cls._formatters:
            raise ValueError(
                f"Unsupported format: {format_type}. "
                f"Supported: {', '.join(cls._formatters.keys())}"
            )
        return cls._formatters[format_type]()

    @classmethod
    def list_formats(cls) -> List[str]:
        """List supported formats."""
        return list(cls._formatters.keys())
