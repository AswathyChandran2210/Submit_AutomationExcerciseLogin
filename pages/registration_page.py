from playwright.sync_api import Page, expect

class RegistrationPage:
    def __init__(self, page: Page):
        self.page = page
        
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

    def register_new_user(self, name: str, email: str, password: str, address_info: dict):
        """Runs the entire user signup process from initial modal to complete address details."""
        try:
            print("--- Running Component: register_new_user() ---")
            
            # Step 1: Initial Name/Email submission
            self.signup_name.wait_for(state="visible")
            self.signup_name.fill(name)
            self.signup_email.fill(email)
            self.signup_button.click()
            print(f"Submitted name '{name}' and dynamic email '{email}' for signup.")
            
            # Step 2: Account Information Form
            self.title_mr.wait_for(state="visible") # ensures second page load is complete
            self.title_mr.check()
            self.password.fill(password)
            self.days_dropdown.select_option("10")
            self.months_dropdown.select_option(label="March")
            self.years_dropdown.select_option("1991")
            
            # Step 3: Detailed Address Information Form
            self.first_name.fill(address_info.get("first_name", ""))
            self.last_name.fill(address_info.get("last_name", ""))
            self.company.fill(address_info.get("company", ""))
            self.address.fill(address_info.get("address", ""))
            self.address2.fill(address_info.get("address2", ""))
            self.country_dropdown.select_option(address_info.get("country", ""))
            self.state.fill(address_info.get("state", ""))
            self.city.fill(address_info.get("city", ""))
            self.zipcode.fill(address_info.get("zipcode", ""))
            self.mobile_number.fill(address_info.get("mobile_number", ""))
            
            # Step 4: Finalize
            self.create_account_button.click()
            print("Filled registration forms and submitted 'Create Account'.")
            
            # Verify "Account Created!" message was actually generated
            expect(self.account_created_msg).to_be_visible(timeout=10000)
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
