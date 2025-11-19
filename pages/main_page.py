from .base_page import BasePage
from playwright.sync_api import Page
import allure


class MainPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.about_link = "//a[@href='#about']"
        self.services_link = "//a[@href='#services']"
        self.contacts_link = "//a[@href='#contact']"
        self.vacancies_link = "//a[@href='#specializations']"
        self.reviews_link = "//a[@href='#testimonials']"

        self.about_section = "#about"
        self.services_section = "#services"
        self.contacts_section = "#contact"
        self.vacancies_section = "#specializations"
        self.reviews_section = "#testimonials"

    @allure.step("Click on About section")
    def click_about(self):
        self.click_element(self.about_link, "About section")

    @allure.step("Click on Services section")
    def click_services(self):
        self.click_element(self.services_link, "Services section")
        self.wait_for_element_visible(self.services_section)

    @allure.step("Click on Contacts section")
    def click_contacts(self):
        self.click_element(self.contacts_link, "Contacts section")
        self.wait_for_element_visible(self.contacts_section)

    @allure.step("Click on Vacancies section")
    def click_vacancies(self):
        self.click_element(self.vacancies_link, "Vacancies section")

    @allure.step("Click on Reviews section")
    def click_reviews(self):
        self.click_element(self.reviews_link, "Reviews section")

    @allure.step("Check navigation elements presence")
    def check_navigation_presence(self):
        """Check that all navigation elements are present"""
        elements = {
            "About link": self.about_link,
            "Services link": self.services_link,
            "Contacts link": self.contacts_link,
            "Vacancies link": self.vacancies_link,
            "Reviews link": self.reviews_link,
        }

        for name, selector in elements.items():
            if self.page.is_visible(selector):
                print(f"✓ {name} is visible")
            else:
                print(f"✗ {name} is NOT visible")