def wait_for_page_load(page, timeout=30000):
    """Wait for page to load completely"""
    page.wait_for_load_state("networkidle", timeout=timeout)
    page.wait_for_load_state("domcontentloaded", timeout=timeout)


def take_screenshot(page, name="screenshot"):
    """Take screenshot and attach to allure report"""
    import allure
    screenshot = page.screenshot()
    allure.attach(screenshot, name, allure.attachment_type.PNG)