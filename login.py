# login test
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Initialize the Chrome driver
driver = webdriver.Chrome()

# Step 1: Open the login page
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(2)

# Step 2: Enter valid credentials
driver.find_element(By.ID, "username").send_keys("student")
driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()
time.sleep(2)

# Step 3: Check for successful login
if "Logged In Successfully" in driver.page_source:
    print("✅ Test Passed: Valid login successful.")
else:
    print("❌ Test Failed: Valid login unsuccessful.")

# Step 4: Test invalid credentials
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.find_element(By.ID, "username").send_keys("wronguser")
driver.find_element(By.ID, "password").send_keys("wrongpass")
driver.find_element(By.ID, "submit").click()
time.sleep(2)

if "Your username is invalid!" in driver.page_source:
    print("✅ Test Passed: Invalid login correctly rejected.")
else:
    print("❌ Test Failed: Invalid login not handled.")

driver.quit()
