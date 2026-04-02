import os
import sys
import time
import pytest

# Add the project root directory to sys.path to easily import from pages/ and utils/
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from playwright.sync_api import sync_playwright
from pages.login_page import LoginPage
from utils.config import BASE_URL, EMAIL, PASSWORD, EXPECTED_USER_NAME

def test_successful_login():
    """
    Test scenario for successful login.
    Expected to be run either standalone via Python or via Pytest.
    """
    # Initialize Playwright in a context manager
    with sync_playwright() as p:
        print("\n--- Starting Test ---")
        try:
            # 1. Launch browser in headed mode (headless=False)
            # 2. Add slow_mo=500 to visually see actions
            browser = p.chromium.launch(channel="msedge", headless=False, slow_mo=500)
            context = browser.new_context()
            page = context.new_page()
            
            # Initialize Page Object
            login_page = LoginPage(page)
            
            # 3. Open website
            login_page.navigate(BASE_URL)
            
            # 4. Click on "Signup / Login"
            login_page.click_login_link()
            
            # 5 & 6. Enter given credentials and click Login
            login_page.enter_credentials_and_submit(EMAIL, PASSWORD)
            
            # 7. Verify successful login 
            is_logged_in = login_page.verify_login_success(EXPECTED_USER_NAME)
            assert is_logged_in == True, "Login validation failed! User is not logged in."
            
            # 8. Capture screenshot after successful login
            # Ensure screenshots folder exists
            screenshots_dir = os.path.join(project_root, "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            
            screenshot_path = os.path.join(screenshots_dir, "login_success.png")
            page.screenshot(path=screenshot_path)
            print(f"Screenshot taken and saved to: {screenshot_path}")
            
            # 9. Wait for 3-5 seconds before closing browser
            print("Action completed. Waiting for 4 seconds before closing browser...")
            time.sleep(4)
            
        except Exception as e:
            print(f"Test failed with error: {e}")
            raise
        
        finally:
            # 10. Close browser
            if 'browser' in locals():
                browser.close()
                print("Browser closed successfully.")
            print("--- Test Ended ---")

if __name__ == "__main__":
    # Support for running test directly specifying the file: python tests/test_login.py
    test_successful_login()
