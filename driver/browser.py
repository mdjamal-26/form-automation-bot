from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from config.settings import HEADLESS

def get_driver():
    options = webdriver.ChromeOptions()

    if HEADLESS:
        options.add_argument("--headless=new")

    options.add_argument("--start-maximized")   # 👈 YAHAN add karo
    options.add_argument("--disable-notifications")

    driver = webdriver.Chrome(options=options)
    return driver



