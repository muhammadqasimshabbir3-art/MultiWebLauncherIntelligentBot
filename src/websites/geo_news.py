"""Geo News website automation module."""
import time
from src.browser_automation import BrowserDriver
from src.credentials import Credentials
from src.locator import GeoNewsLocator
from src.logger import logger


class GeoNewsAutomation:
    """Automation handler for Geo News website."""

    def __init__(
        self,
    ) -> None:
        """Initialize Geo News automation."""
        self.credentials = Credentials()
        self.browser = BrowserDriver()
        self.locators = GeoNewsLocator()
        logger.info("Geo News automation initialized")

    def search_and_navigate(self) -> None:
        logger.info("Starting Geo News search and navigation")

        try:
            self.browser.navigate_to(self.locators.youtube_url)
            time.sleep(15)
            self.browser.fill_input(self.locators.search_locator, "Geo News")
            logger.info("Search query entered: Geo News")
            self.browser.click(self.locators.click_search_locator)
            self.browser.wait_for_element(self.locators.click_geo_locator, timeout=30)
            self.browser.click(self.locators.click_geo_locator)
            logger.info("Geo News automation completed successfully")

        except Exception as e:
            logger.error(f"Error during Geo News automation: {e}", exc_info=True)
            try:
                screenshot_path = "output/screenshots/geo_news_error.png"
                self.browser.capture_page_screenshot(screenshot_path)
                logger.info(f"Screenshot saved at: {screenshot_path}")
            except Exception as ss_err:
                logger.error(f"Failed to capture screenshot: {ss_err}")
            raise

