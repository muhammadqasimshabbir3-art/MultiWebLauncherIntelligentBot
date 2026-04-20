"""All config variables goes here."""

import os
from pathlib import Path

from pydantic import ConfigDict, Field, PrivateAttr
from pydantic_settings import BaseSettings as PydanticBaseSettings


def get_env_file() -> str | Path:
    """Get the config for the environment."""
    is_production = os.getenv("THOUGHTFUL_PRODUCTION", "false").lower() == "true"
    if is_production:
        return ".env.production"
    return ".env.development"


class BaseSettings(PydanticBaseSettings):
    """Base settings."""

    model_config = ConfigDict(
        case_sensitive=True,
        env_file=get_env_file(),
        extra="ignore",
    )


class BitbucketConfig(BaseSettings):
    """Bitbucket config."""

    BITBUCKET_USERNAME: str = Field(default="")
    BITBUCKET_PASSWORD: str = Field(default="")


class CredentialsConfig(BaseSettings):
    """Credentials config."""

    CHROME_EMAIL: str = Field(default="")
    CHROME_EMAIL_PASSWORD: str = Field(default="")
    KAGGLE_USER_NAME: str = Field(default="")
    KAGGLE_PASSWORD: str = Field(default="")
    ZINDI_USER_NAME: str = Field(default="")
    ZINDI_PASSWORD: str = Field(default="")


class JiraConfig(BaseSettings):
    """Jira config."""

    JIRA_PROJECT_KEY: str = Field(default="BASIC_AUTOMATE")
    JIRA_WEBHOOK_URL: str = Field(default="")
    DEFAULT_ASSIGNEE: str = Field(default="")


class DirectoriesConfig(BaseSettings):
    """Directories config."""

    TEMP: Path = Path().cwd() / "temp"
    OUTPUT: Path = Path(os.getenv("ROBOT_ARTIFACTS", str(Path().cwd() / "output")))
    TEST_DATA: Path = Path().cwd() / "test_data"
    DEV_DATA: Path = Path().cwd() / "devdata"


class BrowserConfig(BaseSettings):
    """Browser config."""

    MAKE_SCREENSHOT: bool = Field(default=False)
    HEADLESS: bool = Field(default=True)
    WAIT_TIME: int = Field(default=15)


class Config(BaseSettings):
    """Static class container for all variables."""

    _APP_NAME: str = PrivateAttr("Basic Automate Multi Web Opening")
    IN_PRODUCTION: bool = Field(default=False, alias="THOUGHTFUL_PRODUCTION")
    RC_PROCESS_RUN_ID: str | None = Field(default=None)
    BITBUCKET: BitbucketConfig = Field(default_factory=BitbucketConfig)
    CREDENTIALS: CredentialsConfig = Field(default_factory=CredentialsConfig)
    BUG_CATCHER: JiraConfig = Field(default_factory=JiraConfig)
    DIRECTORIES: DirectoriesConfig = Field(default_factory=DirectoriesConfig)
    BROWSER: BrowserConfig = Field(default_factory=BrowserConfig)
    SLACK_NOTIFICATIONS_CHANNEL_ID: str = Field(default="")

    @property
    def APP_NAME(self) -> str:
        """Get the app name."""
        return self._APP_NAME

    @property
    def LOCAL_RUN(self) -> bool:
        """Determine if the run is local."""
        return self.RC_PROCESS_RUN_ID is None

    @property
    def FABRIC_ENVIRONMENT(self) -> str:
        """Get the fabric environment."""
        return "production" if self.IN_PRODUCTION else "development"


CONFIG = Config()
