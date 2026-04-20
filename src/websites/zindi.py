"""Zindi website automation module."""
import time

from src.bitwraden_credentials import BitwardenCredentialManagement
from src.browser_automation import BrowserDriver
from src.credentials import Credentials
from src.locator import ZindiLocator
from src.logger import logger
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



class ZindiAutomation:
    """Automation handler for Zindi website."""

    def __init__(
        self,
    ) -> None:
        """Initialize Zindi automation."""
        self.browser = BrowserDriver()
        self.credentials = Credentials()
        self.locators = ZindiLocator()
        logger.info("Zindi automation initialized")
        self.bitwarden = BitwardenCredentialManagement()
        bitwarden = BitwardenCredentialManagement()
        self.all_items = bitwarden.get_credential("zindi_credentials")
        # Extract username and password
        self.input = type("Input", (), {})()
        self.input.email = self.all_items.get("username")
        self.input.email_password = self.all_items.get("password")

    def login(
        self,
    ) -> None:
        """Log in to Zindi account."""
        logger.info("Starting Zindi login process")
        self.browser.wait_for_page_load(timeout=5)
        self.browser.navigate_to(self.locators.zindi_url)
        self.close_zindi_popup()
        self.handle_cookie_consent()
        self.close_zindi_popup()
        self.browser.wait_for_element_clickable(self.locators.zindi_signin_button, timeout=5)
        self.browser.click(self.locators.zindi_signin_button)
        self.browser.wait_for_element(self.locators.zindi_user_name, timeout=5)
        self.browser.fill_input(self.locators.zindi_user_name, self.input.email)
        self.browser.wait_for_element(self.locators.zindi_user_password, timeout=5)
        self.browser.fill_input(self.locators.zindi_user_password, self.input.email_password)
        self.browser.wait_for_element_clickable(self.locators.zindi_signin, timeout=5)
        self.browser.click(self.locators.zindi_signin)
        self.browser.wait_for_page_load(timeout=15)
        logger.info("Zindi login completed successfully")

    def close_zindi_popup(self):
        logger.info("🔍 Checking for Zindi popup overlay...")

        try:
            wait = WebDriverWait(self.browser.driver, 5)
            overlay = wait.until(
                EC.presence_of_element_located(
                    (By.CSS_SELECTOR, "div.ReactModal__Overlay")
                )
            )

            logger.info("⚠️ Zindi popup detected — attempting safe dismiss")
            ActionChains(self.browser.driver).move_by_offset(5, 5).click().perform()
            time.sleep(1)

            self.browser.driver.execute_script("""
                const overlay = document.querySelector('div.ReactModal__Overlay');
                if (overlay) overlay.remove();
            """)
            logger.info("✅ Popup force-removed successfully")

        except TimeoutException:
            logger.info("ℹ️ Popup not present — continuing safely")

    def handle_cookie_consent(self) -> None:
        """Handle cookie consent popup by clicking 'Accept' button."""
        logger.info("Checking for cookie consent popup...")
        try:
            wait = WebDriverWait(self.browser.driver, 5)
            accept_button = wait.until(EC.element_to_be_clickable((By.XPATH,self.locators.popup_accept)))
            accept_button.click()
            logger.info("Cookie consent popup accepted successfully.")
            time.sleep(1)
        except TimeoutException:
            logger.info("Cookie consent popup not found or already handled.")
        except Exception as e:
            logger.warning(f"Could not handle cookie consent popup: {e}. Continuing anyway...")

    def navigate_to_competition(
        self,
    ) -> None:
        """Navigate to competition and submissions page."""
        logger.info("Navigating to Zindi competition")
        time.sleep(5)
        self.browser.click(self.locators.zindi_competition)
        time.sleep(10)
        logger.info("Successfully opened Zindi competition")

    def download_submission_file(
        self,
    ) -> None:
        """..."""
        logger.info("Starting Zindi submission file download")
        scroll_step = 300
        max_scroll = 4000
        current = 0
        while current <= max_scroll:
            elements = self.browser.driver.find_elements("xpath", self.locators.download_button)
            if elements:
                element = elements[0]
                self.browser.driver.execute_script("arguments[0].click();", element)
                time.sleep(5)
                logger.info("✔️ Download clicked successfully!")
                return
            self.browser.driver.execute_script(f"window.scrollBy(0, {scroll_step});")
            current += scroll_step
            time.sleep(1)
            logger.info(f"Scrolled: {current}px")
        logger.error("❌ Download button not found after scrolling.")
