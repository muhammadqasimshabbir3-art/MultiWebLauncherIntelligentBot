"""Kaggle website automation module."""
import time

# from pydoc import browse
from selenium.webdriver.common.by import By

from src.bitwraden_credentials import BitwardenCredentialManagement
from src.browser_automation import BrowserDriver
from src.credentials import Credentials
from src.locator import KaggleLocator
from src.logger import logger


class KaggleAutomation:
    """Automation handler for Kaggle website."""

    def __init__(
        self,
    ) -> None:
        """Initialize Kaggle automation."""
        self.credentials = Credentials()
        self.browser = BrowserDriver()
        self.locators = KaggleLocator()
        self.bitwarden = BitwardenCredentialManagement()

        # Load Kaggle credentials from Bitwarden
        bitwarden = BitwardenCredentialManagement()
        self.all_items = bitwarden.get_credential("kaggle_credentials")
        # Extract username and password
        self.input = type("Input", (), {})()
        self.input.email = self.all_items.get("username")
        self.input.email_password = self.all_items.get("password")
        logger.info("Kaggle automation initialized")

    def login(
        self,
    ) -> None:
        """Log in to Kaggle account."""
        logger.info("Starting Kaggle login process")
        self.browser.navigate_to(self.locators.kaggle_url)
        self.browser.click(self.locators.kaggle_signin_submit_button)
        self.browser.click(self.locators.kaggle_cookies)
        self.browser.wait_for_element_clickable(self.locators.kaggle_signin_with_email, timeout=5)
        self.browser.click(self.locators.kaggle_signin_with_email)
        self.browser.fill_input(self.locators.kaggle_user_email, self.input.email)
        self.browser.fill_input(self.locators.kaggle_user_password, self.input.email_password)
        self.browser.click(self.locators.kaggle_signin_submit_button)
        self.browser.wait_for_page_load(timeout=5)
        logger.info("Kaggle login completed successfully")

    def navigate_to_competition(
        self,
    ) -> None:
        """Navigate to a specific Kaggle competition."""
        logger.info("Navigating to Kaggle competition")
        self.browser.wait_for_element_clickable(self.locators.page_menu, timeout=10)
        self.browser.click(self.locators.page_menu)
        self.browser.click(self.locators.kaggle_competition, timeout=10)
        self.browser.click(self.locators.kaggle_competition)
        self.browser.wait_for_element_clickable(self.locators.competitions_your_work, timeout=20)
        self.browser.click(self.locators.competitions_your_work)
        self.browser.wait_for_element_clickable(self.locators.your_work_search_bar, timeout=5)
        self.browser.click(self.locators.your_work_search_bar)
        self.browser.wait_for_element(self.locators.your_work_competition, timeout=5)
        self.browser.fill_input(self.locators.your_work_competition, "backpack prediction challenge")
        self.browser.wait_for_element_clickable(self.locators.backpack_prediction_challenge, timeout=10)
        self.browser.click(self.locators.backpack_prediction_challenge)
        time.sleep(3)
        logger.info("Successfully navigated to Kaggle competition")

    def download_submission_file(
        self,
    ) -> None:
        """Download submission file from Kaggle."""
        logger.info("Starting Kaggle submission file download")
        time.sleep(5)
        self.browser.click(self.locators.Data)
        time.sleep(2)
        max_scrolls = 15
        for i in range(max_scrolls):
            logger.info(f"Scrolling attempt: {i + 1}/{max_scrolls}")
            self.browser.driver.execute_script("window.scrollBy(0, 300);")
            time.sleep(1.5)
            elements = self.browser.driver.find_elements(By.XPATH, self.locators.data_page)
            if elements:
                target = elements[0]
                logger.info("Target element found! Scrolling into center view...")
                self.browser.driver.execute_script(
                    """
                    arguments[0].scrollIntoView({block: 'center', inline: 'center'});
                """,
                    target,
                )
                time.sleep(1.5)
                self.browser.driver.execute_script(
                    """
                    arguments[0].style.border='3px solid red';
                """,
                    target,
                )
                self.browser.driver.execute_script("arguments[0].click();", target)
                break
            else:
                logger.info("Element not found, scrolling more...")
        else:
            logger.error("ERROR: Element not found after full scrolling!")
