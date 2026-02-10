from Page import VerificationandPreferences
import os
Signup_URL = "https://authorized-partner.vercel.app"
first_name = "Lata"
last_name = "Thakurathi"
# email = "latathakurathi@gmail.com"
phone = "9828788812"
password = "Test@1234"
confirm_password = "Test@1234"
name="rita"
agency_name="general"
email_place="hari@gmail.com"
website_name="pinky.com"
place="bazar"
student_number="20"
subject="maths"
per_num="80"
registration_number ="90909090"
certificate = "test certificate"
Resources_dir = os.path.dirname(os.path.abspath(__file__))
def get_VerificationandPreferences():
    return os.path.join(Resources_dir, "image_jpg")
