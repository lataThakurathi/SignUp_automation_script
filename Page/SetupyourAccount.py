import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Setupaccount:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 40)

    def wait_for_page(self):
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Your First Name']")
            )
        )

    def first_title(self, first_name):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Your First Name']")
            )
        )
        field.clear()
        field.send_keys(first_name)

    def last_title(self, last_name):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.NAME, "lastName")
            )
        )
        field.clear()
        field.send_keys(last_name)

    def email_place(self, email):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@type='email']")
            )
        )
        field.clear()
        field.send_keys(email)

    def select_country(self):
        dropdown = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[@role='combobox']")
            )
        )
        dropdown.click()

        # bang = self.wait.until(
        #     EC.presence_of_element_located(
        #         (By.XPATH, "//option[contains(@value,'880')]")
        #     )
        # )
        # self.driver.execute_script("arguments[0].scrollIntiView(true);", bang)
        # time.sleep(2)
        # bang.click()


    def phone_number(self, phone):
        phone_input = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@name='phoneNumber']")
            )
        )
        phone_input.clear()
        phone_input.send_keys(phone)

    def password_input(self, password):
        password_field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@name='password']")
            )
        )
        password_field.clear()
        password_field.send_keys(password)

    def confirm_password_input(self, confirm_password):
            confirm_field = self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//input[@name='confirmPassword']")
                )
            )
            confirm_field.clear()  # optional, ensures field is empty
            confirm_field.send_keys(confirm_password)

    def click_next_button(self):
            next_button = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
            )
            next_button.click()
