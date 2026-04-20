"""Credentials management module."""

from src.config import CONFIG


class Credentials:
    """Credentials to log in to various accounts."""

    def __init__(self):
        """Initialize credentials from config."""
        self.chrome_email = CONFIG.CREDENTIALS.CHROME_EMAIL
        self.chrome_email_password = CONFIG.CREDENTIALS.CHROME_EMAIL_PASSWORD
        self.kaggle_user_name = CONFIG.CREDENTIALS.KAGGLE_USER_NAME
        self.kaggle_password = CONFIG.CREDENTIALS.KAGGLE_PASSWORD
        self.zindi_user_name = CONFIG.CREDENTIALS.ZINDI_USER_NAME
        self.zindi_password = CONFIG.CREDENTIALS.ZINDI_PASSWORD
        self.kaggle_user_email = CONFIG.CREDENTIALS.KAGGLE_USER_NAME
        self.kaggle_user_password = CONFIG.CREDENTIALS.KAGGLE_PASSWORD
