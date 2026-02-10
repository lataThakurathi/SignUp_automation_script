import time
import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class professional_experience:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 40)



    def years_of_experience(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[@role='combobox']")
            )
        )
        field.clear()
        field.click()

    def select_drop(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//option[@value='2']")
            )
        )
        field.clear()
        field.click()


    def number_of_students_recruited_annually(self, student_number):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='Enter an approximate number.']")
            )
        )
        field.clear()
        field.send_keys(student_number)

    def focus_area(self,subject):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='E.g., Undergraduate admissions to Canada.']")
            )
        )
        field.clear()
        field.send_keys(subject)

    def success_metrics(self, per_num):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//input[@placeholder='E.g., 90% ']")
            )
        )
        field.clear()
        field.send_keys(per_num)

    def services_provided(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//label[text()='Career Counseling']")
            )
        )
        field.clear()
        field.send_keys()

    def next_but(self,):
        field = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//button[@type='submit']")
            )
        )
        field.clear()
        field.click()





