# API Client

An async Python client for interacting with the [JSONPlaceholder](https://jsonplaceholder.typicode.com) fake REST API.  
Built with `httpx` and `pydantic`, it provides structured responses via `APIResponse` models.  
Includes test coverage with `pytest` and follows `wemake-python-styleguide` linting rules.  

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

## Testing

Type checking:

```bash
mypy .
```

Import sorting:

```bash
isort . --check-only
```

Linting:

```bash
flake8 .
```

Run tests with coverage:

```bash
pytest --cov=api_client --cov=schema --cov-report=term-missing
```

## Docker Setup

To run the client via docker and test it, run following sequence of commands:

Build:

```bash
docker build -t api-client-test .
```

Run:
```bash
docker run --rm api-client-test
```
