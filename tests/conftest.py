import sys
import os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__) + '/..'))

import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    """Fixture to provide a page object for each test"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()
        yield page
        browser.close()


@pytest.fixture(scope="function")
def main_page(page):
    """Fixture to provide MainPage object"""
    from pages.main_page import MainPage
    return MainPage(page)