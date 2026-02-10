import time
import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from resources.resources import first_name, last_name, phone,password,confirm_password,name,agency_name,email_place,website_name,place,student_number,subject,per_num,registration_number,certificate,get_VerificationandPreferences

from Page.AccountSetUp import AccountSetup
from Page.AgencyDetails import agency_field
from Page.ProfessionalExperience import professional_experience
from Page.VerificationandPreferences import verification_preferences


def test_signup():
    options = Options()
    options.add_argument("-private")
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()

    try:
        account = AccountSetup(driver)

        account.open_test_site()
        account.open_mail_site()

        account.switch_to_mail_tab()
        account.mail_copy()

        account.switch_to_test_tab()
        account.terms_and_policy()

        account.setup_account(
            first_name,
            last_name,
            phone,
            password
        )

        time.sleep(10)  # can later replace with wait
        account.switch_to_mail_tab()
        # OTP copy logic here

        account.scroll_copy_otp()
        account.switch_to_test_tab()
        # account.switch_to_mail_tab()
        account.email_verification()


        agency_details=agency_field(driver)
        agency_details.name_title(name)
        agency_details.role_name(agency_name)
        agency_details.email_name(email_place)
        agency_details.website_place(website_name)
        agency_details.address(place)
        agency_details.drop_down()
        agency_details.select_option()
        agency_details.next_btn()

        prof_exp = professional_experience(driver)
        prof_exp.years_of_experience()
        prof_exp.select_drop()
        prof_exp.number_of_students_recruited_annually(student_number)
        prof_exp.focus_area(subject)
        prof_exp.success_metrics(per_num)
        prof_exp.services_provided()
        prof_exp.next_but()

        verifi_preferences = verification_preferences(driver)
        verifi_preferences.Business_Registration(registration_number)
        verifi_preferences.Preferred_Countries()
        verifi_preferences.select_country()
        verifi_preferences.select_institution()
        verifi_preferences.certification_details_0ptional(certificate)
        verifi_preferences.select_institution()
















    finally:
        # driver.quit()
        pass

if __name__ == "__main__":
   pytest.main(["Test/test_account_setup.py"])