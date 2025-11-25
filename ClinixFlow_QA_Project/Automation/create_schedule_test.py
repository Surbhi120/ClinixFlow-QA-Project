from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://clinixflow.example.com/schedules")

driver.find_element(By.ID, "create-btn").click()
driver.find_element(By.ID, "clinician").send_keys("Dr. Smith")
driver.find_element(By.ID, "date").send_keys("2025-02-20")
driver.find_element(By.ID, "start").send_keys("08:00")
driver.find_element(By.ID, "end").send_keys("16:00")
driver.find_element(By.ID, "save-btn").click()

time.sleep(3)
print("Schedule created successfully.")
driver.quit()
