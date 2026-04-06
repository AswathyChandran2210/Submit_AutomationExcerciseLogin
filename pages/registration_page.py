from playwright.sync_api import Page, expect

class RegistrationPage:
    def __init__(self, page: Page):
        self.page = page
        
        # Missing Shared Locators used by tests
        self.header_signup_login = page.locator("a[href='/login']")
        
        # Locators
        self.signup_name = page.locator("input[data-qa='signup-name']")
        self.signup_email = page.locator("input[data-qa='signup-email']")
        self.signup_button = page.locator("button[data-qa='signup-button']")
        
        self.title_mr = page.locator("input[id='id_gender1']")
        self.password = page.locator("input[data-qa='password']")
        self.days_dropdown = page.locator("select[data-qa='days']")
        self.months_dropdown = page.locator("select[data-qa='months']")
        self.years_dropdown = page.locator("select[data-qa='years']")
        
        self.first_name = page.locator("input[data-qa='first_name']")
        self.last_name = page.locator("input[data-qa='last_name']")
        self.company = page.locator("input[data-qa='company']")
        self.address = page.locator("input[data-qa='address']")
        self.address2 = page.locator("input[data-qa='address2']")
        self.country_dropdown = page.locator("select[data-qa='country']")
        self.state = page.locator("input[data-qa='state']")
        self.city = page.locator("input[data-qa='city']")
        self.zipcode = page.locator("input[data-qa='zipcode']")
        self.mobile_number = page.locator("input[data-qa='mobile_number']")
        
        self.create_account_button = page.locator("button[data-qa='create-account']")
        self.account_created_msg = page.locator("text=Account Created!")
        self.continue_button = page.locator("a[data-qa='continue-button']")
        self.existing_email_error = page.locator("text=Email Address already exist!")
        self.logout_link = page.locator("a[href='/logout']")

    def navigate(self, url: str):
        self.page.goto(url)

    def click_signup_login(self):
        self.header_signup_login.click()

    def submit_initial_signup(self, name: str, email: str):
        self.signup_name.fill(name)
        self.signup_email.fill(email)
        self.signup_button.click()

    def verify_existing_email_error(self) -> bool:
        try:
            expect(self.existing_email_error).to_be_visible(timeout=3000)
            return True
        except:
            return False

    def fill_account_information(self, user_data: dict):
        self.title_mr.scroll_into_view_if_needed()
        self.title_mr.check()
        self.password.scroll_into_view_if_needed()
        self.password.fill(user_data.get("password", ""))
        self.days_dropdown.scroll_into_view_if_needed()
        self.days_dropdown.select_option(user_data.get("dob_day", "1"))
        self.months_dropdown.select_option(label=user_data.get("dob_month", "January"))
        self.years_dropdown.select_option(user_data.get("dob_year", "2000"))

    def fill_address_information(self, address_info: dict):
        self.first_name.scroll_into_view_if_needed()
        self.first_name.fill(address_info.get("first_name", ""))
        self.last_name.fill(address_info.get("last_name", ""))
        self.company.fill(address_info.get("company", ""))
        self.address.scroll_into_view_if_needed()
        self.address.fill(address_info.get("address", ""))
        self.address2.fill(address_info.get("address2", ""))
        
        # Ensure dropdown is loaded and visible before interacting
        self.country_dropdown.scroll_into_view_if_needed()
        self.country_dropdown.wait_for(state="attached", timeout=10000)
        self.country_dropdown.select_option(address_info.get("country", ""))
        
        self.state.scroll_into_view_if_needed()
        self.state.fill(address_info.get("state", ""))
        self.city.fill(address_info.get("city", ""))
        
        self.zipcode.scroll_into_view_if_needed()
        self.zipcode.fill(address_info.get("zipcode", ""))
        self.mobile_number.scroll_into_view_if_needed()
        self.mobile_number.fill(address_info.get("mobile_number", ""))

    def verify_account_created(self) -> bool:
        try:
            self.create_account_button.click()
            expect(self.account_created_msg).to_be_visible(timeout=3000)
            return True
        except:
            return False

    def click_logout(self):
        if self.logout_link.is_visible():
            self.logout_link.click()

    def register_user(self, user_data: dict, dynamic_email: str = None):
        """Runs the entire user signup process from initial modal to complete address details."""
        try:
            print("--- Running Component: register_user() ---")
            email_to_use = dynamic_email if dynamic_email else user_data.get("email", "")
            
            # Step 1: Initial Name/Email submission
            self.signup_name.wait_for(state="visible")
            self.signup_name.fill(user_data.get("name", ""))
            self.signup_email.fill(email_to_use)
            self.signup_button.click()
            print(f"Submitted name '{user_data.get('name')}' and email '{email_to_use}' for signup.")
            
            # Wait for page transition and rendering to complete to avoid targeting closed elements
            self.page.wait_for_load_state("domcontentloaded")
            
            # Step 2: Account Information Form
            self.title_mr.wait_for(state="visible", timeout=15000)
            self.fill_account_information(user_data)
            
            # Step 3: Detailed Address Information Form
            self.fill_address_information(user_data)
            
            # Step 4: Finalize
            self.create_account_button.scroll_into_view_if_needed()
            # Use force=True occasionally if ad overlays randomly block bottom-screen buttons
            self.create_account_button.click(force=True)
            print("Filled registration forms and submitted 'Create Account'.")
            
            # Verify "Account Created!" message was actually generated
            expect(self.account_created_msg).to_be_visible(timeout=15000)
            print("Successfully verified 'Account Created!' message.")
            
        except Exception as e:
            print(f"Error during new user registration flow: {e}")
            raise

    def click_continue(self):
        """Click the 'Continue' button specifically after successful registration occurs."""
        try:
            self.continue_button.click()
            print("Clicked 'Continue' button.")
        except Exception as e:
            print(f"Error clicking continue: {e}")
            raise
