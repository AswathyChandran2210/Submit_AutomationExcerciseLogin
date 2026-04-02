import os
import sys
import time
import pytest
from datetime import datetime
from playwright.sync_api import sync_playwright

# Add the project root directory to sys.path to easily import from pages/ and utils/
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage
from utils.config import BASE_URL

def test_registration_existing_email():
    """Negative Test Case: Registration with an existing email."""
    print("\n--- Starting Negative Registration Test ---")
    with sync_playwright() as p:
        # 1. Launch browser in headed mode
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()
        
        reg_page = RegistrationPage(page)
        
        try:
            # 2. Navigate to URL
            reg_page.navigate(BASE_URL)
            
            # 3. Click Signup / Login
            reg_page.click_signup_login()
            
            # 4 & 5. Enter Name & Existing Email, then click Signup
            reg_page.submit_initial_signup("David", "davidwilliam@gmail.com")
            
            # 6. Verify error message
            is_error_displayed = reg_page.verify_existing_email_error()
            assert is_error_displayed == True, "Expected 'Email Address already exist!' message was not displayed."
            print("Successfully verified existing email error message.")
            
            # 7. Capture screenshot
            screenshots_dir = os.path.join(project_root, "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshots_dir, "registration_error.png")
            page.screenshot(path=screenshot_path)
            print(f"Error screenshot saved to {screenshot_path}")
            
            # 8. Wait for 3 seconds before closing browser
            print("Action completed. Waiting 3 seconds...")
            time.sleep(3)
            
        except AssertionError as e:
            print(f"Assertion failed: {e}")
            raise
        except Exception as e:
            print(f"Negative test failed with unexpected error: {e}")
            raise
        finally:
            browser.close()
            print("--- Negative Registration Test Ended ---\n")


def test_registration_new_user_and_login():
    """Positive Test Case: New user registration followed by a valid login."""
    print("\n--- Starting Positive Registration Test ---")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()
        
        reg_page = RegistrationPage(page)
        login_page = LoginPage(page)
        
        # 1. Generate unique email using timestamp (avoids duplications in re-runs)
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        unique_email = f"davidwilliam_{timestamp}@gmail.com"
        password = "dw@tt34"
        name = "David"
        
        try:
            # Navigate to URL and initiate signup
            reg_page.navigate(BASE_URL)
            reg_page.click_signup_login()
            
            # 2. Fill registration form with previously generated unique email
            print(f"Registering with dynamically generated email: {unique_email}")
            reg_page.submit_initial_signup(name, unique_email)
            
            # 3. Fill account information (Password and DOB)
            reg_page.fill_account_information(password=password, day="10", month="March", year="1991")
            
            # 4. Fill detailed address information
            address_info = {
                "first_name": "David",
                "last_name": "William",
                "company": "SKinfotech",
                "address": "skinfotech, USA",
                "address2": "washington",
                "country": "United States",
                "state": "Washington",
                "city": "DC",
                "zipcode": "4556",
                "mobile_number": "7878878789"
            }
            reg_page.fill_address_information(address_info)
            
            # 5 & 6. Verify "Account Created!" success message
            is_created = reg_page.verify_account_created()
            assert is_created == True, "Account Creation Verification Failed! The success message wasn't visible."
            print("Successfully verified Account Created message.")
            
            # 8. Capture registration success screenshot
            screenshots_dir = os.path.join(project_root, "screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            reg_screenshot_path = os.path.join(screenshots_dir, "registration_success.png")
            page.screenshot(path=reg_screenshot_path)
            print(f"Registration success screenshot saved to {reg_screenshot_path}")
            
            # 7. Click Continue
            reg_page.click_continue()
            
            # ----------------------------------------------------
            # 3. Login with Newly Created User Scenario
            # ----------------------------------------------------
            print("\n--- Starting Login Verification for Newly Created User ---")
            
            # 1. Click Logout (User might be automatically forced into logged-in status after reg)
            reg_page.click_logout()
            
            # 2. Go back to Login section
            # (Logout typically redirects, but to be robust, click the header link if necessary)
            login_page.click_login_link()
            
            # 3 & 4. Enter the newly created generic credentials and submit
            print(f"Attempting login with newly created email: {unique_email}")
            login_page.enter_credentials_and_submit(unique_email, password)
            
            # 5. Verify "Logged in as David"
            is_logged_in = login_page.verify_login_success(name)
            assert is_logged_in == True, "Login validation for the new user failed."
            print(f"Successfully verified login for new user: {name}")
            
            # 6. Capture successful login screenshot
            login_screenshot_path = os.path.join(screenshots_dir, "login_new_user.png")
            page.screenshot(path=login_screenshot_path)
            print(f"Login newly created user screenshot saved to {login_screenshot_path}")
            
            # Wait for 3 seconds before closing so user can visualize completion
            print("Action completed. Waiting 3 seconds...")
            time.sleep(3)
            
        except AssertionError as e:
            print(f"Assertion failed: {e}")
            raise
        except Exception as e:
            print(f"Positive Registration / Login test failed with unexpected error: {e}")
            raise
        finally:
            browser.close()
            print("--- Positive Registration Test Ended ---")
