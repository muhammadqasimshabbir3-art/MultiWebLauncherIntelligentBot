# Basic Automate Multi Web Opening

This automation bot automates web interactions for multiple websites including Geo News, Kaggle, and Zindi.

## Installation

Install all dependencies using UV:

```bash
uv venv
uv sync --all-packages
uv run pre-commit install
```

or using make:

```bash
make install
```

## Configuration

### Environment Variables

For local development, set the following environment variables:

- `BITBUCKET_USERNAME` - Bitbucket username
- `BITBUCKET_PASSWORD` - Bitbucket password
- `CHROME_EMAIL` - Chrome/Google account email
- `CHROME_EMAIL_PASSWORD` - Chrome/Google account password
- `KAGGLE_USER_NAME` - Kaggle username/email
- `KAGGLE_PASSWORD` - Kaggle password
- `ZINDI_USER_NAME` - Zindi username/email
- `ZINDI_PASSWORD` - Zindi password

### Configuration Files

You can also create `.env.development` or `.env.production` files with these variables.

For Robocorp deployment, credentials are retrieved from Bitbucket Vault.

## Execution

### Local Development

```bash
uv run python src/task.py
```

or

```bash
make run
```

### Robocorp Deployment

The bot is automatically deployed to Robocorp when pushed to:
- `feature/*` or `bugfix/*` branches - deploys to **DEV**
- `master` branch - deploys to **PROD**

## Testing

Run tests with coverage:

```bash
uv run pytest
```

or

```bash
make test
```

## Code Quality

Run linting and formatting:

```bash
make lint
make format
```

Run pre-commit hooks:

```bash
make check
```

## Project Structure

```
.
├── src/
│   ├── config.py              # Configuration management
│   ├── credentials.py         # Credentials management
│   ├── locator.py             # Web element locators
│   ├── process.py             # Process orchestration
│   ├── browser_automation.py  # Browser automation utilities
│   ├── task.py                # Main entry point
│   ├── bitbucket_client.py    # Bitbucket API client
│   ├── sharepoint.py          # SharePoint integration
│   ├── jira_setup.py          # Jira integration
│   └── websites/
│       ├── geo_news.py        # Geo News automation
│       ├── kaggle.py          # Kaggle automation
│       └── zindi.py           # Zindi automation
├── tests/                     # Test files
├── bin/                       # Utility scripts
├── pyproject.toml             # Project dependencies
├── conda.yaml                 # Conda environment
├── robot.yaml                 # Robocorp configuration
├── bitbucket-pipelines.yml    # CI/CD pipeline
└── makefile                   # Development commands
```

## Features

- **Multi-website automation**: Supports Geo News, Kaggle, and Zindi
- **UV package management**: Modern Python package management
- **Robocorp integration**: Deploy to Robocorp workspace
- **Bitbucket CI/CD**: Automated testing and deployment
- **Jira integration**: Error tracking and reporting
- **SharePoint integration**: File operations support
- **Pre-commit hooks**: Code quality enforcement
- **Pytest testing**: Comprehensive test coverage

## Deployment

Pushing branches to the repo will automatically trigger:

- **Pre-commit checks**: Code quality validation
- **Unit tests**: Automated test execution
- **Deployment**: Automatic deployment to Robocorp workspace

- `feature/*` or `bugfix/*` - deploy to **DEV** environment
- `master` - deploy to **PROD** environment

