import os
import pytest
import allure
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page_fixture(request):
    """
    A custom pytest fixture that initializes the Playwright browser context
    and yields a new page object for the test. We attach it to request.node
    so our makereport hook can access it for failure screenshots.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()
        
        # Attach the page to the test request node
        setattr(request.node, "page", page)
        
        yield page
        
        browser.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook that runs for each test phase. Here we check if the test call failed.
    If it did, we grab the page object attached to the item and take a screenshot,
    unconditionally attaching it to the Allure report.
    """
    outcome = yield
    report = outcome.get_result()
    
    # We only care about exactly the 'call' phase failing
    if report.when == "call" and report.failed:
        # Retrieve the page element that we set into the test node
        page = getattr(item, "page", None)
        if page:
            try:
                screenshot_bytes = page.screenshot()
                allure.attach(
                    screenshot_bytes,
                    name=f"failure_screenshot_{item.name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception as e:
                print(f"Failed to capture screenshot: {e}")
