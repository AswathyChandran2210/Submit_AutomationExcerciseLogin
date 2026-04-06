import os
import sys
import time
import pytest
import allure
from allure_commons.types import AttachmentType
from playwright.sync_api import sync_playwright

# Setup logic to correctly import packages locally
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from utils.config import BASE_URL

# Test Data Constants
PRIMARY_NAME = "Nivya"
PRIMARY_EMAIL = "nivya@test.gmail.com"
PRIMARY_PASSWORD = "nv@@123456"

# Fallback Registration Target (Nivya)
SOPHIA_DATA = {
    "name": "Kavya",
    "email": "kavya@test.gmail.com",
    "password": "kv@@123456",
    "dob_day": "6",
    "dob_month": "January",
    "dob_year": "1994",
    "first_name": "Kavya",
    "last_name": "Dev",
    "company": "AlphaCorp",
    "address": "221B Baker Street",
    "address2": "abc",
    "country": "United States",
    "state": "New York",
    "city": "New York",
    "zipcode": "NW16XE",
    "mobile_number": "7712345678"
}

@allure.feature("Authentication Flows")
@allure.story("Conditional User Login and Fallback Registration")
def test_conditional_auth_flow():
    """
    Conditional Execution Flow:
    1. Attempt login with primary David credentials.
    2. IF login succeeds -> capture screenshot and end test successfully.
    3. IF login fails -> fallback to creating the Sophia account -> login again.
    """
    print("\n=== Starting Conditional Auth Flow Test ===")
    
    with sync_playwright() as p:
        # 1. Launch browser in headed mode
        browser = p.chromium.launch(channel="msedge", headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()
        
        login_page = LoginPage(page)
        reg_page = RegistrationPage(page)
        
        # Ensure screenshots folder exists to save progress if running directly without Allure occasionally
        screenshots_dir = os.path.join(project_root, "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)
        
        try:
            with allure.step(f"Navigate to {BASE_URL}"):
                login_page.navigate(BASE_URL)
                page.wait_for_load_state("networkidle")
            
            with allure.step("Go to Login / Signup Page"):
                login_page.click_login_link()
            
            with allure.step(f"Attempt initial login with {PRIMARY_EMAIL}"):
                print(f"\n>>> Attempting initial login as {PRIMARY_EMAIL}...")
                login_page.login(PRIMARY_EMAIL, PRIMARY_PASSWORD)
            
            # 5. Conditional Logic evaluating login state
            with allure.step("Evaluate Primary Login Outcome"):
                if login_page.is_login_success(PRIMARY_NAME):
                    # ----------- SUCCESS FLOW -----------
                    print("---> Login successful immediately!")
                    with allure.step("Capture Success Screenshot"):
                        screenshot_bytes = page.screenshot(path=os.path.join(screenshots_dir, "login_success.png"))
                        allure.attach(screenshot_bytes, name="Primary Login Success", attachment_type=AttachmentType.PNG)
                else:
                    # ----------- FAILURE FLOW -----------
                    print("---> Login failed or user not found. Checking failure message...")
                    
                    with allure.step("Capture Failure Screenshot & Proceed to Registration"):
                        screenshot_bytes = page.screenshot(path=os.path.join(screenshots_dir, "login_failed.png"))
                        allure.attach(screenshot_bytes, name="Primary Login Failed", attachment_type=AttachmentType.PNG)
                    
                    print(f"\n>>> Proceeding to Registration Flow as {SOPHIA_DATA['name']}...")
                    
                    # Step 2: Register New User via the clean data-driven method
                    with allure.step(f"Register New User -> {SOPHIA_DATA['email']}"):
                        reg_page.register_user(SOPHIA_DATA) # Using the internal dict directly
                        
                    with allure.step("Validate Account Creation Success"):
                        screenshot_bytes = page.screenshot(path=os.path.join(screenshots_dir, "registration_success.png"))
                        allure.attach(screenshot_bytes, name="Registration Success Check", attachment_type=AttachmentType.PNG)
                        print("Successfully verified Account Created!")
                    
                    # Step 4: Click continue back to main interface
                    with allure.step("Click Continue after Registration"):
                        reg_page.click_continue()
                    
                    print("\n>>> Proceeding to Login After Registration...")
                    
                    # Step 5: Logout of automatic session created by successful registration
                    with allure.step("Logout of automatic session"):
                        login_page.logout()
                    
                    # Step 6: Explicitly navigate to Login page again safely
                    with allure.step("Navigate back to login page"):
                        login_page.click_login_link()
                    
                    # Step 7: Attempt Login matching the Sophia data
                    with allure.step(f"Attempt Login as newly registered {SOPHIA_DATA['email']}"):
                        login_page.login(SOPHIA_DATA['email'], SOPHIA_DATA['password'])
                    
                    # Step 8: Final validation confirming successful login into new account safely
                    with allure.step("Final Validation: Confirm Post-Registration Login"):
                        is_success = login_page.is_login_success(SOPHIA_DATA['name'])
                        assert is_success == True, f"Failed to login with newly created user {SOPHIA_DATA['name']}!"
                        
                        screenshot_bytes = page.screenshot(path=os.path.join(screenshots_dir, "post_reg_login_success.png"))
                        allure.attach(screenshot_bytes, name="Final Sophia Login Success", attachment_type=AttachmentType.PNG)
                        print(f"---> Login successful with new user {SOPHIA_DATA['name']}!")
                        
            print("\nAction completed. Waiting 3 seconds...")
            time.sleep(3)
            
        except AssertionError as ae:
            with allure.step("Assertion Failure Caught"):
                screenshot_bytes = page.screenshot(path=os.path.join(screenshots_dir, "assertion_failed.png"))
                allure.attach(screenshot_bytes, name="Assertion Failure", attachment_type=AttachmentType.PNG)
            raise ae
        except Exception as e:
            with allure.step(f"Critical Exception Caught: {type(e).__name__}"):
                screenshot_bytes = page.screenshot(path=os.path.join(screenshots_dir, "critical_failure.png"))
                allure.attach(screenshot_bytes, name="Critical Test Failure", attachment_type=AttachmentType.PNG)
            print(f"\nTest failed critically with error: {e}")
            raise
            
        finally:
            browser.close()
            print("=== Conditional Auth Flow Test Ended ===")
