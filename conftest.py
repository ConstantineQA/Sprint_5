import pytest
import random
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import (
    REGISTARTION_BUTTON,
    NO_ACCOUNT_BUTTON,
    EMAIL_INPUT,
    PASSWORD_INPUT,
    SUBMIT_PASSWORD_INPUT,
    CREATE_ACCOUNT_BUTTON,
    LOGIN_BUTTON,
    REGISTARTION_POP_UP
)

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()
    driver.get("https://qa-desk.education-services.ru/")
    yield driver
    driver.quit()

#генерация email
@pytest.fixture
def new_email():
    return f"test_{random.randint(1000, 9999)}@yandex.ru"

#генерация пароля
@pytest.fixture
def random_password():
    return str(random.randint(1000, 9999))

#создание дефолтного пользователя
@pytest.fixture(scope="function")
def new_user(driver, new_email, random_password):
    password = random_password
    WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(REGISTARTION_BUTTON))
    driver.find_element(*REGISTARTION_BUTTON).click()
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
    driver.find_element(*NO_ACCOUNT_BUTTON).click()
    WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located(EMAIL_INPUT))

    #заполняем форму регистрации
    driver.find_element(*EMAIL_INPUT).send_keys(new_email)
    driver.find_element(*PASSWORD_INPUT).send_keys(password)
    driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(password)
    driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
    driver.get("https://qa-desk.education-services.ru/")

    yield {"email": new_email, "password": password}

#логин зарегистрированного ранее пользователя
@pytest.fixture(scope="function")
def login_user(driver, new_user):
    email = new_user["email"]
    password = new_user["password"]

    WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(REGISTARTION_BUTTON))
    driver.find_element(*REGISTARTION_BUTTON).click()
    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(LOGIN_BUTTON))

    driver.find_element(*EMAIL_INPUT).send_keys(email)
    driver.find_element(*PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver, 5).until(expected_conditions.invisibility_of_element_located(REGISTARTION_POP_UP))

    return driver
