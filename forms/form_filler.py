from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config.settings import FORM_URL, WAIT_TIME
import time

def fill_form(driver, data):
    """Ek user ka form fill karke submit karta hai"""
    driver.get(FORM_URL)
    wait = WebDriverWait(driver, WAIT_TIME)

    # First Name
    driver.find_element(By.ID, "firstName").send_keys(data["first_name"])

    # Last Name
    driver.find_element(By.ID, "lastName").send_keys(data["last_name"])

    # Email
    driver.find_element(By.ID, "userEmail").send_keys(data["email"])

    # Gender (Radio button)
    gender = data["gender"]
    driver.find_element(
        By.XPATH, f"//label[text()='{gender}']"
    ).click()

    # Mobile
    driver.find_element(By.ID, "userNumber").send_keys(data["mobile"])

    # Hobby (Checkbox)
    hobby = data["hobby"]
    driver.find_element(
        By.XPATH, f"//label[text()='{hobby}']"
    ).click()

    # City / Address
    driver.find_element(By.ID, "currentAddress").send_keys(data["city"])

    # Submit button
    submit_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "submit"))
    )
    driver.execute_script("arguments[0].click();", submit_btn)

    time.sleep(2)