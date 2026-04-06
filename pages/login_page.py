from playwright.sync_api import Page, expect
import allure

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Locators
        self.signup_login_link = page.locator("a[href='/login']")
        self.email_input = page.locator("input[data-qa='login-email']")
        self.password_input = page.locator("input[data-qa='login-password']")
        self.login_button = page.locator("button[data-qa='login-button']")
        self.logout_link = page.locator("a[href='/logout']")
        self.login_error_msg = page.locator("text=Your email or password is incorrect!")
        
    @allure.step("Navigate to URL: {url}")
    def navigate(self, url: str):
        """Navigate to a specified URL."""
        try:
            self.page.goto(url)
            print(f"Navigated to: {url}")
        except Exception as e:
            print(f"Error navigating: {e}")
            raise

    @allure.step("Click 'Signup / Login' link from header")
    def click_login_link(self):
        """Clicks the generic login link in the header."""
        try:
            self.signup_login_link.wait_for(state="visible")
            self.signup_login_link.click()
            print("Clicked on 'Signup / Login' link")
        except Exception as e:
            print(f"Error clicking 'Signup / Login': {e}")
            raise

    @allure.step("Fill login credentials and submit (Email: {email})")
    def login(self, email: str, password: str):
        """Fills in the login credentials and submits."""
        try:
            self.email_input.wait_for(state="visible")
            self.email_input.fill(email)
            self.password_input.fill(password)
            self.login_button.click()
            print(f"Attempted login with email: {email}")
        except Exception as e:
            print(f"Error during login form submission: {e}")
            raise

    @allure.step("Verify successful login for user: {expected_name}")
    def is_login_success(self, expected_name: str) -> bool:
        """Verifies if login was successful by checking the 'Logged in as' text."""
        try:
            user_label = self.page.locator(f"text=Logged in as {expected_name}")
            # Use shorter timeout here just in case we are branching logic dynamically
            expect(user_label).to_be_visible(timeout=3000)
            print(f"Successfully verified login for user: {expected_name}")
            return True
        except:
            return False

    @allure.step("Verify login failed via error message")
    def is_login_failed(self) -> bool:
        """Verifies if login failed by checking for the incorrect credentials message."""
        try:
            # We don't want tests failing permanently if it doesn't show up, so we catch the timeout error
            expect(self.login_error_msg).to_be_visible(timeout=3000)
            print("Detected login failed message.")
            return True
        except:
            return False
            
    @allure.step("Log out the user")
    def logout(self):
        """Clicks the logout link if it is visible to end session."""
        try:
            if self.logout_link.is_visible():
                self.logout_link.click()
                print("Clicked 'Logout' link manually.")
        except Exception as e:
            print(f"Error clicking logout: {e}")
            raise
