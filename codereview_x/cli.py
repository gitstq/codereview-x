"""Command-line interface for CodeReview-X."""

import os
import sys
from pathlib import Path
from typing import Optional

import click
from colorama import init, Fore, Style

from . import __version__
from .config import Config
from .reviewer import CodeReviewer
from .formatters import FormatterFactory

# Initialize colorama
init(autoreset=True)


def print_banner():
    """Print application banner."""
    banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   {Fore.GREEN}██████╗ ██████╗ ██████╗ ███████╗██████╗ ██╗   ██╗███████╗{Fore.CYAN}   ║
║   {Fore.GREEN}██╔════╝██╔═══██╗██╔══██╗██╔════╝██╔══██╗██║   ██║██╔════╝{Fore.CYAN}   ║
║   {Fore.GREEN}██║     ██║   ██║██║  ██║█████╗  ██████╔╝██║   ██║█████╗  {Fore.CYAN}   ║
║   {Fore.GREEN}██║     ██║   ██║██║  ██║██╔══╝  ██╔══██╗╚██╗ ██╔╝██╔══╝  {Fore.CYAN}   ║
║   {Fore.GREEN}╚██████╗╚██████╔╝██████╔╝███████╗██║  ██║ ╚████╔╝ ███████╗{Fore.CYAN}   ║
║    {Fore.GREEN}╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝╚═╝  ╚═╝  ╚═══╝  ╚══════╝{Fore.CYAN}   ║
║                                                               ║
║              {Fore.YELLOW}AI-Powered Code Review Tool v{__version__}{Fore.CYAN}              ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
    click.echo(banner)


@click.group()
@click.version_option(version=__version__, prog_name="codereview-x")
@click.option("--config", "-c", type=click.Path(), help="Configuration file path")
@click.pass_context
def cli(ctx, config):
    """CodeReview-X: Lightweight AI-powered code review tool."""
    ctx.ensure_object(dict)
    ctx.obj["config"] = Config(config)


@cli.command()
@click.argument("file_path", type=click.Path(exists=True))
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.option("--format", "-f", default="markdown", help="Output format (markdown/html/json)")
@click.pass_context
def file(ctx, file_path, output, format):
    """Review a single file."""
    print_banner()

    config = ctx.obj["config"]
    reviewer = CodeReviewer(config)

    click.echo(f"{Fore.BLUE}Reviewing file: {file_path}{Style.RESET_ALL}\n")

    result = reviewer.review_file(file_path)

    # Format output
    formatter = FormatterFactory.create(format)
    formatted = formatter.format({file_path: result})

    if output:
        with open(output, "w", encoding="utf-8") as f:
            f.write(formatted)
        click.echo(f"{Fore.GREEN}Review saved to: {output}{Style.RESET_ALL}")
    else:
        click.echo(formatted)


@cli.command()
@click.argument("dir_path", type=click.Path(exists=True))
@click.option("--recursive", "-r", is_flag=True, default=True, help="Review recursively")
@click.option("--pattern", "-p", multiple=True, help="File patterns to include")
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.option("--format", "-f", default="markdown", help="Output format")
@click.pass_context
def directory(ctx, dir_path, recursive, pattern, output, format):
    """Review all files in a directory."""
    print_banner()

    config = ctx.obj["config"]
    reviewer = CodeReviewer(config)

    patterns = list(pattern) if pattern else None

    click.echo(f"{Fore.BLUE}Reviewing directory: {dir_path}{Style.RESET_ALL}\n")

    results = reviewer.review_directory(dir_path, recursive, patterns)

    # Format output
    formatter = FormatterFactory.create(format)
    formatted = formatter.format(results)

    if output:
        with open(output, "w", encoding="utf-8") as f:
            f.write(formatted)
        click.echo(f"{Fore.GREEN}Review saved to: {output}{Style.RESET_ALL}")
    else:
        click.echo(formatted)


@cli.command()
@click.argument("code")
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.option("--format", "-f", default="markdown", help="Output format")
@click.pass_context
def string(ctx, code, output, format):
    """Review a code string directly."""
    print_banner()

    config = ctx.obj["config"]
    reviewer = CodeReviewer(config)

    click.echo(f"{Fore.BLUE}Reviewing code string...{Style.RESET_ALL}\n")

    result = reviewer.review_string(code)

    # Format output
    formatter = FormatterFactory.create(format)
    formatted = formatter.format({"input": result})

    if output:
        with open(output, "w", encoding="utf-8") as f:
            f.write(formatted)
        click.echo(f"{Fore.GREEN}Review saved to: {output}{Style.RESET_ALL}")
    else:
        click.echo(formatted)


@cli.command()
@click.option("--repo", "-r", default=".", help="Repository path")
@click.option("--source", "-s", help="Source branch/commit")
@click.option("--target", "-t", help="Target branch/commit")
@click.option("--output", "-o", type=click.Path(), help="Output file path")
@click.option("--format", "-f", default="markdown", help="Output format")
@click.pass_context
def diff(ctx, repo, source, target, output, format):
    """Review git diff."""
    print_banner()

    config = ctx.obj["config"]
    reviewer = CodeReviewer(config)

    click.echo(f"{Fore.BLUE}Reviewing git diff...{Style.RESET_ALL}\n")

    result = reviewer.review_git_diff(repo, target, source)

    # Format output
    formatter = FormatterFactory.create(format)
    formatted = formatter.format({"git-diff": result})

    if output:
        with open(output, "w", encoding="utf-8") as f:
            f.write(formatted)
        click.echo(f"{Fore.GREEN}Review saved to: {output}{Style.RESET_ALL}")
    else:
        click.echo(formatted)


@cli.command()
@click.option("--path", "-p", default=".codereview-x.yml", help="Config file path")
def init_config(path):
    """Initialize configuration file."""
    print_banner()

    if os.path.exists(path):
        click.echo(f"{Fore.YELLOW}Config file already exists: {path}{Style.RESET_ALL}")
        if not click.confirm("Overwrite?"):
            return

    config = Config()
    config.save(path)

    click.echo(f"{Fore.GREEN}Configuration file created: {path}{Style.RESET_ALL}")
    click.echo(f"{Fore.CYAN}Please edit the file to add your API keys.{Style.RESET_ALL}")


@cli.command()
def providers():
    """List supported AI model providers."""
    from .models import ModelFactory

    print_banner()

    providers = ModelFactory.list_providers()
    click.echo(f"{Fore.CYAN}Supported AI model providers:{Style.RESET_ALL}")
    for provider in providers:
        click.echo(f"  {Fore.GREEN}- {provider}{Style.RESET_ALL}")


@cli.command()
def formats():
    """List supported output formats."""
    from .formatters import FormatterFactory

    print_banner()

    formats = FormatterFactory.list_formats()
    click.echo(f"{Fore.CYAN}Supported output formats:{Style.RESET_ALL}")
    for fmt in formats:
        click.echo(f"  {Fore.GREEN}- {fmt}{Style.RESET_ALL}")


def main():
    """Entry point."""
    cli()


if __name__ == "__main__":
    main()
