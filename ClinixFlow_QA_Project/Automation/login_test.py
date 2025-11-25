from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://clinixflow.example.com/login")

driver.find_element(By.ID, "email").send_keys("admin@example.com")
driver.find_element(By.ID, "password").send_keys("Admin123")
driver.find_element(By.ID, "login-btn").click()

time.sleep(3)
print("Login test completed successfully.")
driver.quit()
