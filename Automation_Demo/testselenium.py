from selenium import webdriver
from time import sleep
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.python.org")
sleep(5)

print(driver.title)
search_bar = driver.find_element(By.NAME, "q") 

search_bar.clear()

search_bar.send_keys("getting started with python")

driver.find_element(By.NAME, "submit").click()
sleep(3)

print(driver.current_url)

driver.close()