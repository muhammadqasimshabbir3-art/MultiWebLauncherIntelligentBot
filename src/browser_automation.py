"""Browser automation utilities for Selenium interactions."""
import time
from typing import Optional
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.config import CONFIG
from src.logger import logger


class BrowserDriver:
    """Browser driver class for Selenium web automation."""

    def __init__(self, headless: Optional[bool] = None) -> None:
        """Initialize browser driver.

        Args:
            headless: Run browser in headless mode (defaults to config)
        """

        headless = headless if headless is not None else CONFIG.BROWSER.HEADLESS
        options = webdriver.ChromeOptions()
        # if headless:
        #     options.add_argument("--headless=new")
        #     options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-blink-features=AutomationControlled")
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        if not headless:
            self.driver.maximize_window()
            self.wait = WebDriverWait(self.driver, CONFIG.BROWSER.WAIT_TIME)
            logger.info("Browser driver initialized")

    def capture_page_screenshot(self, name: str = "error.png") -> str:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", name)
        self.driver.save_screenshot(path)
        logger.error(f"Screenshot saved at {path}")
        return path

    def navigate_to(self, url: str) -> None:
        """Navigate to a URL.

        Args:
            url: URL to navigate to
        """
        logger.debug(f"Navigating to: {url}")
        self.driver.get(url)
        self.driver.maximize_window()
        logger.info(f"Successfully navigated to: {url}")


    def click(self, xpath: str, timeout: Optional[int] = None) -> None:
        wait_time = timeout or CONFIG.BROWSER.WAIT_TIME
        wait = WebDriverWait(self.driver, wait_time)

        logger.debug(f"Clicking element: {xpath}")

        try:
            # 1️⃣ Try clicking WITHOUT scrolling
            element = wait.until(EC.visibility_of_element_located((By.XPATH, xpath)))
            element.click()
            logger.debug(f"Clicked without scroll: {xpath}")
            return

        except (TimeoutException, ElementClickInterceptedException):
            logger.debug(f"Element not clickable without scroll, trying with scroll: {xpath}")

        # 2️⃣ Scroll only if needed
        element = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

        wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        element.click()

        logger.debug(f"Clicked after scrolling: {xpath}")

    def fill_input(self, xpath: str, text: str, timeout: Optional[int] = None) -> None:
        wait = WebDriverWait(self.driver, timeout or CONFIG.BROWSER.WAIT_TIME)
        logger.debug(f"Filling input: {xpath}")
        try:
            element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            self.driver.execute_script("arguments[0].focus();", element)
            element.clear()
            element.send_keys(text)
            logger.debug(f"Successfully filled input: {xpath}")
        except Exception as e:
            self.capture_page_screenshot("fill_input_error.png")
            logger.exception(f"Failed to fill input: {xpath}")
            raise

    def get_element_text(self, xpath: str, timeout: Optional[int] = None) -> str:
        """Get text content from an element by XPath.

        Args:
            xpath: XPath selector of the element
            timeout: Optional timeout in seconds (uses default if not provided)

        Returns:
            Text content of the element
        """
        wait = WebDriverWait(self.driver, timeout or CONFIG.BROWSER.WAIT_TIME)
        logger.debug(f"Getting text from element: {xpath}")
        element = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        text = element.text
        logger.debug(f"Retrieved text from element: {xpath}")
        return text

    def wait_for_element(self, xpath: str, timeout: Optional[int] = None) -> None:
        """Wait for an element to be present.

        Args:
            xpath: XPath selector of the element
            timeout: Optional timeout in seconds (uses default if not provided)
        """
        wait = WebDriverWait(self.driver, timeout or CONFIG.BROWSER.WAIT_TIME)
        logger.debug(f"Waiting for element: {xpath}")
        wait.until(EC.presence_of_element_located((By.XPATH, xpath)))
        logger.debug(f"Element found: {xpath}")

    def wait_for_element_clickable(self, xpath: str, timeout: Optional[int] = None) -> None:
        """Wait for an element to be clickable.

        Args:
            xpath: XPath selector of the element
            timeout: Optional timeout in seconds (uses default if not provided)
        """
        wait = WebDriverWait(self.driver, timeout or CONFIG.BROWSER.WAIT_TIME)
        logger.debug(f"Waiting for element to be clickable: {xpath}")
        time.sleep(5)
        wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        logger.debug(f"Element is clickable: {xpath}")

    def wait_for_page_load(self, timeout: Optional[int] = None) -> None:
        """Wait for page to load completely.

        Args:
            timeout: Optional timeout in seconds (uses default if not provided)
        """
        wait = WebDriverWait(self.driver, timeout or CONFIG.BROWSER.WAIT_TIME)
        logger.debug("Waiting for page to load")
        wait.until(lambda driver: driver.execute_script("return document.readyState") == "complete")
        logger.debug("Page loaded successfully")

    def close(self) -> None:
        """Close the browser driver."""
        logger.info("Closing browser driver")
        self.driver.quit()

    def quit(self) -> None:
        """Quit the browser driver (alias for close)."""
        self.close()
