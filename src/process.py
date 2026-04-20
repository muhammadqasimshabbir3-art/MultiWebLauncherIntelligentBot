"""Process orchestration module for automation workflows."""

from src.logger import logger
from src.websites.geo_news import GeoNewsAutomation
from src.websites.kaggle import KaggleAutomation
from src.websites.zindi import ZindiAutomation


class AutomationOrchestrator:
    """Orchestrates automation workflows for multiple websites."""

    def __init__(self) -> None:
        """Initialize automation orchestrator."""
        logger.info("Automation orchestrator initialized")

    def run_geo_news_automation(self) -> None:
        """Execute Geo News automation workflow."""
        logger.info("Starting Geo News automation workflow")
        automation = GeoNewsAutomation()
        automation.search_and_navigate()
        logger.info("Geo News automation workflow completed")

    def run_kaggle_automation(self) -> None:
        """Execute Kaggle automation workflow."""
        logger.info("Starting Kaggle automation workflow")
        automation = KaggleAutomation()
        automation.login()
        automation.navigate_to_competition()
        automation.download_submission_file()
        logger.info("Kaggle automation workflow completed")

    def run_zindi_automation(self) -> None:
        """Execute Zindi automation workflow."""
        logger.info("Starting Zindi automation workflow")
        automation = ZindiAutomation()
        automation.login()
        automation.navigate_to_competition()
        automation.download_submission_file()
        logger.info("Zindi automation workflow completed")

    def execute(self) -> None:
        """Execute all automation workflows."""
        logger.info("Starting automation execution")
        self.run_zindi_automation()
        self.run_geo_news_automation()
        self.run_kaggle_automation()
        logger.info("Automation execution completed")
