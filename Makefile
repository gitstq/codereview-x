.PHONY: install install-dev test lint format clean build publish

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"

test:
	pytest tests/ -v --cov=codereview_x --cov-report=term-missing

lint:
	flake8 codereview_x/ tests/
	mypy codereview_x/

format:
	black codereview_x/ tests/

clean:
	rm -rf build/ dist/ *.egg-info/ .pytest_cache/ .coverage/ htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

build: clean
	python -m build

publish: build
	python -m twine upload dist/*
