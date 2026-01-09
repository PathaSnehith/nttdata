from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

@given("the user is on the login page")
def step_open_login(context):
    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service)
    context.driver.get("https://the-internet.herokuapp.com/login")

@when("the user enters valid credentials")
def step_enter_credentials(context):
    context.driver.find_element(By.ID, "username").send_keys("tomsmith")
    context.driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    context.driver.find_element(By.CSS_SELECTOR, "button").click()

@then("the user should be logged in")
def step_verify_login(context):
    assert "Secure Area" in context.driver.page_source
    context.driver.quit()
