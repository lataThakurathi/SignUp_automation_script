import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class verification_preferences:


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 40)

    def Business_Registration(self, registration_number):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter your registration number']")
            )
        )
        field.clear()
        field.send_keys(registration_number)

    def Preferred_Countries (self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[text()='Select Your Preferred Countries']")
            )
        )
        field.clear()
        field.click()


    def select_country (self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//span[text()='United States of America']")
            )
        )
        field.clear()
        field.send_keys()

    def select_institution (self, ):
            field = self.wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//label[text()='Vocational School']")
                )
            )
            field.clear()
            field.send_keys()

    def certification_details_0ptional(self,certificate):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='E.g., ICEF Certified Education Agent']")
            )
        )
        field.clear()
        field.send_keys(certificate)

    def select_file(self,image):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "(//span[text()='Upload a file'])[1]")
            )
        )
        field.clear()
        field.send_keys(image)

    def click_sumit_btn(self, ):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[text()='Submit']")
            )
        )
        field.clear()
        field.click()



