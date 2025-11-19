import pytest
import allure


@allure.feature("Main Page Navigation")
@allure.story("Navigation through main sections")
class TestMainPageNavigation:

    @allure.title("Test navigation elements presence")
    def test_navigation_elements_presence(self, main_page):
        """Test that all navigation elements are present"""
        main_page.navigate()
        main_page.check_navigation_presence()

    @allure.title("Test navigation to About section")
    def test_navigate_to_about(self, main_page):
        """Test navigation to About section"""
        main_page.navigate()
        main_page.click_about()
        current_url = main_page.get_current_url()
        assert "#about" in current_url, f"URL должен содержать #about, текущий URL: {current_url}"

    @allure.title("Test navigation to Services section")
    def test_navigate_to_services(self, main_page):
        """Test navigation to Services section"""
        main_page.navigate()
        main_page.click_services()
        assert main_page.is_element_visible(
            main_page.services_section), "Services section is not visible after navigation"

    @allure.title("Test navigation to Contacts section")
    def test_navigate_to_contacts(self, main_page):
        """Test navigation to Contacts section"""
        main_page.navigate()
        main_page.click_contacts()
        assert main_page.is_element_visible(
            main_page.contacts_section), "Contacts section is not visible after navigation"

    @allure.title("Test navigation to Vacancies section")
    def test_navigate_to_vacancies(self, main_page):
        """Test navigation to Vacancies section"""
        main_page.navigate()
        main_page.click_vacancies()
        current_url = main_page.get_current_url()
        assert "#specializations" in current_url, f"URL должен содержать #specializations, текущий URL: {current_url}"

    @allure.title("Test navigation to Reviews section")
    def test_navigate_to_reviews(self, main_page):
        """Test navigation to Reviews section"""
        main_page.navigate()
        main_page.click_reviews()
        current_url = main_page.get_current_url()
        assert "#testimonials" in current_url, f"URL должен содержать #testimonials, текущий URL: {current_url}"