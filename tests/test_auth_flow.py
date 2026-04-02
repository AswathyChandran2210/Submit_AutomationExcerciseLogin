import os
import sys
import time
import pytest
from playwright.sync_api import sync_playwright

# Setup logic to correctly import packages locally
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from utils.helpers import generate_dynamic_email

# Test Data Constants
BASE_URL = "https://automationexercise.com/"
TARGET_NAME = "David"
TARGET_EMAIL = "davidwilliam@gmail.com"
TARGET_PASSWORD = "dw@tt34"

def test_conditional_auth_flow():
    """
    Conditional Execution Flow:
    1. Attempt login with provided credentials.
    2. IF login succeeds -> capture screenshot and end test successfully.
    3. IF login fails -> fallback to creating the account newly dynamically -> login dynamically.
    """
    print("\n=== Starting Conditional Auth Flow Test ===")
    
    with sync_playwright() as p:
        # 1. Launch browser in headed mode visually using Edge
        browser = p.chromium.launch(channel="msedge", headless=False, slow_mo=500)
        context = browser.new_context()
        page = context.new_page()
        
        login_page = LoginPage(page)
        reg_page = RegistrationPage(page)
        
        # Ensure screenshots folder exists to save progress
        screenshots_dir = os.path.join(project_root, "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)
        
        try:
            # 2. Navigate to homepage
            login_page.navigate(BASE_URL)
            
            # 3. Go to Login page
            login_page.click_login_link()
            
            # 4. Attempt initial login
            print("\n>>> Attempting initial login...")
            login_page.login(TARGET_EMAIL, TARGET_PASSWORD)
            
            # 5. Conditional Logic evaluating login state
            if login_page.is_login_success(TARGET_NAME):
                # ----------- SUCCESS FLOW -----------
                screenshot_path = os.path.join(screenshots_dir, "login_success.png")
                page.screenshot(path=screenshot_path)
                print(f"---> Login successful immediately! Screenshot saved to {screenshot_path}")
                
            else:
                # ----------- FAILURE FLOW -----------
                print("---> Login failed or user not found. Checking failure message...")
                
                # Check for explicit failure message string
                if login_page.is_login_failed():
                    screenshot_path = os.path.join(screenshots_dir, "login_failed.png")
                    page.screenshot(path=screenshot_path)
                    print(f"Detected login failure. Screenshot saved to {screenshot_path}")
                
                print("\n>>> Proceeding to Registration Flow...")
                
                # Step 1: Generate dynamic email via helper utility
                dynamic_email = generate_dynamic_email(base_name="davidwilliam", domain="gmail.com")
                print(f"Using dynamic email: {dynamic_email}")
                
                # Hardcoded Address details dictionary specifically requested
                address_data = {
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
                
                # Step 2: Register New User via clean method call
                reg_page.register_new_user(
                    name=TARGET_NAME,
                    email=dynamic_email,
                    password=TARGET_PASSWORD,
                    address_info=address_data
                )
                
                # Step 3: Capture registration success screenshot
                reg_success_path = os.path.join(screenshots_dir, "registration_success.png")
                page.screenshot(path=reg_success_path)
                print(f"Registration success screenshot saved to {reg_success_path}")
                
                # Step 4: click continue back to main interface
                reg_page.click_continue()
                
                print("\n>>> Proceeding to Login After Registration...")
                
                # Step 5: Logout of automatic session created by successful registration
                login_page.logout()
                
                # Step 6: Explicitly navigate to Login page again safely
                login_page.click_login_link()
                
                # Step 7: Attempt Login matching dynamically generated email
                login_page.login(dynamic_email, TARGET_PASSWORD)
                
                # Step 8: Final validation confirming successful login into new account safely
                is_success = login_page.is_login_success(TARGET_NAME)
                assert is_success == True, "Failed to login with newly created user!"
                
                # Final Screenshot Capture
                new_login_path = os.path.join(screenshots_dir, "login_new_user.png")
                page.screenshot(path=new_login_path)
                print(f"---> Login successful with new user! Screenshot saved to {new_login_path}")
                
            # Maintain brief visual confirmation prior to immediate close
            print("\nAction completed. Waiting 3 seconds...")
            time.sleep(3)
            
        except Exception as e:
            print(f"\nTest failed critically with error: {e}")
            raise
            
        finally:
            browser.close()
            print("=== Conditional Auth Flow Test Ended ===")
