from playwright.sync_api import Page
import allure


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://effective-mobile.ru"

    def navigate(self):
        """Navigate to the base URL"""
        with allure.step(f"Open {self.base_url}"):
            self.page.goto(self.base_url)
            self.page.wait_for_load_state('networkidle')

    def click_element(self, selector: str, element_name: str):
        """Click on element with allure step"""
        with allure.step(f"Click on {element_name}"):
            self.page.click(selector)

    def get_current_url(self) -> str:
        """Get current page URL"""
        return self.page.url

    def wait_for_url(self, expected_url: str, timeout: int = 10000):
        """Wait for specific URL"""
        with allure.step(f"Wait for URL: {expected_url}"):
            self.page.wait_for_url(expected_url, timeout=timeout)

    def wait_for_element_visible(self, selector: str, timeout: int = 10000):
        """Wait for element to become visible"""
        with allure.step(f"Wait for element {selector} to be visible"):
            self.page.wait_for_selector(selector, state="visible", timeout=timeout)

    def is_element_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return self.page.is_visible(selector)

    def scroll_to_element(self, selector: str):
        """Scroll to specific element"""
        with allure.step(f"Scroll to element {selector}"):
            self.page.evaluate(f"document.querySelector('{selector}').scrollIntoView()")