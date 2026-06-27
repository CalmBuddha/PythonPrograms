# --------------------------
# SELENIUM
# --------------------------
# pip install selenium
# Documentation: https://selenium-python.readthedocs.io/
# --------------------------

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

browser = webdriver.Chrome()
browser.get("https://github.com")

sign_in_link = browser.find_element(By.LINK_TEXT, "Sign in")
sign_in_link.click()

username_field = browser.find_element(By.ID, "login_field")
username_field.send_keys("daale999@gmail.com")

password_field = browser.find_element(By.ID, "password")
password_field.send_keys("123")
password_field.submit()

# profile_link = browser.find_element(
#     By.CSS_SELECTOR, 'div[title="CalmBuddha"]')
# link_label = profile_link.get_attribute("innerHTML")

# profile_link = WebDriverWait(browser, 5).until(
#     EC.presence_of_element_located(
#         (By.XPATH, '//div[@title="CalmBuddha" and text()="CalmBuddha"]')
#     )
# )

# link_label = profile_link.get_attribute("innerHTML")
# assert "CalmBuddha" in link_label

input("Press Enter to close...")
