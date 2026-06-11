import pytest
from locators import (
    REGISTARTION_BUTTON, 
    NO_ACCOUNT_BUTTON,
    EMAIL_INPUT, 
    PASSWORD_INPUT, 
    SUBMIT_PASSWORD_INPUT, 
    CREATE_ACCOUNT_BUTTON,
    PROFILE_NAME,
    PROFILE_AVATAR,
    REGISTARTION_POP_UP,
    ERROR_TEXT_EMAIL,
    ERR_STYLE_INPUT_EMAIL,
    ERR_STYLE_INPUT_PASSWORD,
    ERR_STYLE_INPUT_SUBMIT_PASSWORD
    )
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

class TestRegistration:
    #регистрация нового пользователя
    def test_positive_registration(self, driver, new_email, random_password):
        password = random_password
        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(REGISTARTION_BUTTON))
        driver.find_element(*REGISTARTION_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_BUTTON))

        #заполняем форму регистрации
        driver.find_element(*EMAIL_INPUT).send_keys(new_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.invisibility_of_element_located(REGISTARTION_POP_UP))

        assert driver.find_element(*PROFILE_NAME).text == "User."
        assert driver.find_element(*PROFILE_AVATAR).is_displayed()


    @pytest.mark.parametrize(
            'invalid_email',
            [
                "address",
                "@test.ru",
                "test@.com",
                "test@domain.",
                "test@domain..com",
                "test@domain.c",
                "test@domain.123",
                "test test@domain.com"
            ]
    )
    #регистрация пользователя с некорректным email
    def test_invalid_email(self, driver, invalid_email, random_password):
        password = random_password
        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(REGISTARTION_BUTTON))
        driver.find_element(*REGISTARTION_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_BUTTON))

        #попытка зарегистрироваться с невалидным email
        driver.find_element(*EMAIL_INPUT).send_keys(invalid_email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()
        
        #Проверки состояния pop up и полей после неудачной регистрации
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ERROR_TEXT_EMAIL))
        assert driver.find_element(*ERROR_TEXT_EMAIL).is_displayed()

        assert driver.find_element(*ERR_STYLE_INPUT_EMAIL).is_displayed()
        assert driver.find_element(*ERR_STYLE_INPUT_PASSWORD).is_displayed()
        assert driver.find_element(*ERR_STYLE_INPUT_SUBMIT_PASSWORD).is_displayed()

        #Проверка, что форма не закрыта
        assert driver.find_element(*REGISTARTION_POP_UP).is_displayed()


    #регистрация уже существующего пользователя
    def test_existing_user_registration(self, driver, new_user):
        email = new_user["email"]
        password = new_user["password"]

        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(REGISTARTION_BUTTON))
        driver.find_element(*REGISTARTION_BUTTON).click()
        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(NO_ACCOUNT_BUTTON))
        driver.find_element(*NO_ACCOUNT_BUTTON).click()
        WebDriverWait(driver,5).until(expected_conditions.visibility_of_element_located(CREATE_ACCOUNT_BUTTON))

        #заполняем форму регистрации
        driver.find_element(*EMAIL_INPUT).send_keys(email)
        driver.find_element(*PASSWORD_INPUT).send_keys(password)
        driver.find_element(*SUBMIT_PASSWORD_INPUT).send_keys(password)
        driver.find_element(*CREATE_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(ERROR_TEXT_EMAIL))
        assert driver.find_element(*ERROR_TEXT_EMAIL).is_displayed()

        assert driver.find_element(*ERR_STYLE_INPUT_EMAIL).is_displayed()
        assert driver.find_element(*ERR_STYLE_INPUT_PASSWORD).is_displayed()
        assert driver.find_element(*ERR_STYLE_INPUT_SUBMIT_PASSWORD).is_displayed()

        #Проверка, что форма не закрыта
        assert driver.find_element(*REGISTARTION_POP_UP).is_displayed()
