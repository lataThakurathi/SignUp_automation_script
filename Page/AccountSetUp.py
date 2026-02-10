import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class AccountSetup:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_test_site(self):
        self.driver.get("https://authorized-partner.vercel.app/register")
        assert "authorized-partner" in self.driver.current_url, "Not on authorized partner login page"


    def create_new_account(self):
        signup = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@class,'text-primary')]")))
        self.driver.execute_script("arguments[0].click();", signup)
        assert self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//button[@id='remember']"))), "Not on terms and policy page"
        time.sleep(2)

    def terms_and_policy(self):
        agree = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@id='remember']")))
        time.sleep(2)
        self.driver.execute_script("arguments[0].click();", agree)
        assert agree.get_attribute('aria-checked') == 'true' or 'checked' in agree.get_attribute(
            'class'), "Terms not accepted"

        continueBtn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Continue']")))
        continueBtn.click()

    def setup_account(self, firstName, lastName, Phone, Password):
        action = ActionChains(self.driver)

        first_name_field = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Your First Name']")))
        first_name_field.send_keys(firstName)
        assert first_name_field.get_attribute(
            'value') == firstName, f"First name not set correctly. Expected: {firstName}, Got: {first_name_field.get_attribute('value')}"


        last_name_field = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Enter Your Last Name']")))
        last_name_field.send_keys(lastName)
        assert last_name_field.get_attribute(
            'value') == lastName, f"Last name not set correctly. Expected: {lastName}, Got: {last_name_field.get_attribute('value')}"

        phone_field = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@name='phoneNumber']")))
        phone_field.send_keys(Phone)
        password_field = self.wait.until(EC.presence_of_element_located((By.NAME, "password")))
        password_field.send_keys(Password)

        confirm_password = self.wait.until(EC.presence_of_element_located((By.NAME, "confirmPassword")))
        confirm_password.send_keys(Password)


        email = self.wait.until(EC.presence_of_element_located((By.NAME, "email")))
        email.click()
        action.key_down(Keys.CONTROL).send_keys('v').key_up(Keys.CONTROL).perform()
        assert email.get_attribute('value'), "Email field is empty"

        self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))).click()


    def email_verification(self):
        action = ActionChains(self.driver)

        OTP = self.wait.until(EC.presence_of_element_located((By.XPATH, "//input[@data-input-otp='true']")))
        OTP.click()
        action.key_down(Keys.CONTROL).send_keys('v').perform()
        assert OTP.get_attribute('value'), "OTP field is empty"


        time.sleep(0.5)
        verifyBtn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
        self.driver.execute_script("arguments[0].click();", verifyBtn)


    def open_mail_site(self):
        self.driver.execute_script("window.open('https://1sec-mail.com/');")

    def mail_copy(self):
        copy_mail = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Copy email address']")))
        copy_mail.click()

    def scroll_copy_otp(self):
        action = ActionChains(self.driver)

        scroll = self.wait.until(EC.presence_of_element_located((By.XPATH, "//p[text()='Subject']")))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", scroll)

        OTP_mail = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Signup Confirm OTP']")))
        self.driver.execute_script("arguments[0].click();", OTP_mail)

        iframe = self.wait.until(EC.presence_of_element_located((By.ID, "myContent")))
        self.driver.switch_to.frame(iframe)

        try:
            scrollToEmail = self.wait.until(EC.presence_of_element_located(
                (By.XPATH, "//strong[text()='Thank you for signing up with The Authorized Partner.']")))
            self.driver.execute_script("arguments[0].scrollIntoView(true);", scrollToEmail)
            time.sleep(10)

            otp_element = self.wait.until(EC.presence_of_element_located(
                (By.XPATH, "//p[contains(@style, 'text-align: center') and contains(@style, 'font-size: 24px')]")))
            action.move_to_element(otp_element).double_click().perform()
            time.sleep(2)
            action.key_down(Keys.CONTROL).send_keys('c').key_up(Keys.CONTROL).perform()

        finally:
            self.driver.switch_to.default_content()

    def switch_to_test_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[0])

    def switch_to_mail_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[1])