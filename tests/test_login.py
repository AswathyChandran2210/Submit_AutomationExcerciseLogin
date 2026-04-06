import os
import sys
import time
import pytest
import allure

# Add the project root directory to sys.path to easily import from pages/ and utils/
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from pages.login_page import LoginPage
from utils.config import BASE_URL, EMAIL, PASSWORD, EXPECTED_USER_NAME


@allure.epic("Authentication")
@allure.feature("Login")
@allure.story("Successful Login directly from Homepage")
@allure.title("Verify successful user login with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
def test_successful_login(page_fixture):
    """
    Test scenario for successful login using Pytest fixtures and Allure step definitions.
    """
    print("\n--- Starting Test ---")
    page = page_fixture
    
    try:
        # Initialize Page Object
        login_page = LoginPage(page)
        
        # 3. Open website
        login_page.navigate(BASE_URL)
        
        # 4. Click on "Signup / Login"
        login_page.click_login_link()
        
        # 5 & 6. Enter given credentials and click Login
        login_page.login(EMAIL, PASSWORD)
        
        # 7. Verify successful login 
        is_logged_in = login_page.is_login_success(EXPECTED_USER_NAME)
        assert is_logged_in == True, "Login validation failed! User is not logged in."
        
        # 8. Capture screenshot after successful login using Allure
        with allure.step("Capture screenshot of successful login"):
            screenshot_bytes = page.screenshot()
            allure.attach(
                screenshot_bytes,
                name="login_success",
                attachment_type=allure.attachment_type.PNG
            )
        
        print("Action completed successfully.")
        time.sleep(2)  # Optional pause for visualization
        
    except Exception as e:
        print(f"Test failed with error: {e}")
        raise
    
    finally:
        print("--- Test Ended ---")

if __name__ == "__main__":
    pytest.main(["-v", __file__])
