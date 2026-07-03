from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("file:///C:/Users/User/Downloads/login.html")
time.sleep(2)

def login_test(email, password, expected_result):

    driver.find_element(By.ID, "email").clear()
    driver.find_element(By.ID, "password").clear()

    driver.find_element(By.ID, "email").send_keys(email)
    driver.find_element(By.ID, "password").send_keys(password)

    driver.find_element(By.ID, "loginBtn").click()

    time.sleep(2)

   
    if "dashboard" in driver.current_url:
        actual_result = "success"
    else:
        actual_result = "fail"

    
    if actual_result == expected_result:
        print("PASS ")
    else:
        print("FAIL")

    print("Email:", email)
    print("Password:", password)
    print("Expected:", expected_result)
    print("Actual:", actual_result)
    print("-" * 30)

    
login_test("test@example.com", "123456", "success")


login_test("wrong@email.com", "123456", "fail")


login_test("test@example.com", "000000", "fail")


login_test("", "", "fail")

driver.quit()