from locators import (
    ADD_PUBLICATION_BUTTON, 
    FORM_AUTH_FROM_PUBLICATION,
    FORM_HEADER,
    PRODUCT_NAME,
    PRODUCT_DESCRIPTION,
    PRODUCT_PRICE,
    CITY_DROPDOWN,
    CITY,
    PRODUCT_CATEGORY_DROPDOWN,
    PRODUCT_CATEGORY,
    PRODUCT_CONDITION,
    PUBLICATION_BUTTON,
    CREATE_PRODUCT_FORM,
    PROFILE_AVATAR,
    PUBLICATION_CARD_IN_PROFILE
    )
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

class TestCreatePublication:
    product_name = "Тестовый товар"
    product_description = "Это лучший тестовый товар. Вчера маме такой покупал"
    product_price = 1000

    #проверка перехода к форме авторизации для noAuth юзера по клику на кнопку создания публикации
    def test_create_publication_from_noauth(self, driver):
        WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(ADD_PUBLICATION_BUTTON))
        driver.find_element(*ADD_PUBLICATION_BUTTON).click()
        WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(FORM_AUTH_FROM_PUBLICATION))
        WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(FORM_HEADER))

        assert driver.find_element(*FORM_AUTH_FROM_PUBLICATION).is_displayed()
        assert driver.find_element(*FORM_HEADER).is_displayed()

    #проверка возможности добавить объявление
    def test_create_publication_from_auth(self, driver, login_user):
        WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(ADD_PUBLICATION_BUTTON))
        login_user.find_element(*ADD_PUBLICATION_BUTTON).click()
        publication_button = WebDriverWait(driver,10).until(expected_conditions.visibility_of_element_located(PUBLICATION_BUTTON))
        #название товара
        login_user.find_element(*PRODUCT_NAME).send_keys(self.product_name)
        #категория товара
        login_user.find_element(*PRODUCT_CATEGORY_DROPDOWN).click()
        login_user.find_element(*PRODUCT_CATEGORY).click()
        #состояние товара
        login_user.find_element(*PRODUCT_CONDITION).click()
        #город
        login_user.find_element(*CITY_DROPDOWN).click()
        login_user.find_element(*CITY).click()
        login_user.execute_script("arguments[0].scrollIntoView();", publication_button)
        #описание товара
        login_user.find_element(*PRODUCT_DESCRIPTION).send_keys(self.product_description)
        #цена
        login_user.find_element(*PRODUCT_PRICE).send_keys(self.product_price)
        login_user.find_element(*PUBLICATION_BUTTON).click()

        WebDriverWait(driver,10).until(expected_conditions.invisibility_of_element_located(CREATE_PRODUCT_FORM))
   
        #переход в профиль
        login_user.find_element(*PROFILE_AVATAR).click()
        WebDriverWait(driver, 20).until(expected_conditions.visibility_of_element_located(PUBLICATION_CARD_IN_PROFILE))

        assert login_user.find_element(*PUBLICATION_CARD_IN_PROFILE).is_displayed()
