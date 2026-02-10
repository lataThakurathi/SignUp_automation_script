import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SignupPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def click_button(self):
        signup_btn = self.wait.until(EC.visibility_of_element_located((By.XPATH, "//a//button[contains(text(),'Get Started')]")
            )
        )
        time.sleep(2)
        signup_btn.click()
        print("Get Started button clicked")

    def continue_button(self):
        check_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH,"//div//button[contains(@id,'remember')]")))
        check_btn.click()
        time.sleep(3)

        continue_btn = self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(),'Continue')]")
            )
        )
        continue_btn.click()
        print("Continue button clicked")
