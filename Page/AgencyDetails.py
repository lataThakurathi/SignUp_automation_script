import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class agency_field:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 40)

    def name_title(self,name):
      field=self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Agency Name']")
            )
        )
      field.clear()
      field.send_keys(name)

    def role_name(self, agency_name):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Your Role in Agency']")
            )
        )
        field.clear()
        field.send_keys(agency_name)

    def email_name(self, email_place):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Your Agency Email Address']")
            )
        )
        field.clear()
        field.send_keys(email_place)

    def website_place(self, website_name):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Your Agency Website']")
            )
        )
        field.clear()
        field.send_keys(website_name)

    def address(self, place):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter Your Agency Address']")
            )
        )
        field.clear()
        field.send_keys(place)

    def drop_down(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[@role='combobox']")
            )
        )
        field.clear()
        field.click()

    def select_option(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[text()='Australia']")
            )
        )
        field.clear()
        field.click()

    def next_btn(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[text()='Next']")
            )
        )
        field.clear()
        field.click()



