from selenium.webdriver.common.by import By

# Локаторы для регистрации и авторизации
REGISTARTION_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
REGISTARTION_POP_UP = (By.XPATH, "//form[contains(@class,'popUp_shell')]")
EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
SUBMIT_PASSWORD_INPUT = (By.XPATH, "//input[@name='submitPassword']")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")

#пользователь авторизован
PROFILE_NAME = (By.XPATH, "//h3[contains(@class,'name')]")
PROFILE_AVATAR = (By.XPATH, "//div[@class='flexRow']/button[@class='circleSmall']")

#обработка ошибки валидации email
ERROR_TEXT_EMAIL = (By.XPATH, "//span[text()='Ошибка']")
ERR_STYLE_INPUT_EMAIL = (By.XPATH, "//div[contains(@class,'input_inputError')]/input[@name='email']")
ERR_STYLE_INPUT_PASSWORD = (By.XPATH, "//div[contains(@class,'input_inputError')]/input[@name='password']")
ERR_STYLE_INPUT_SUBMIT_PASSWORD = (By.XPATH, "//div[contains(@class,'input_inputError')]/input[@name='submitPassword']")

#Кнопки Логин и Логаут
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")

#Публикация из noAuth
ADD_PUBLICATION_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")
FORM_HEADER = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")
FORM_AUTH_FROM_PUBLICATION = (By.XPATH, "//form[contains(@class,'popUp_shell')]")

#Публикация из Auth
CREATE_PRODUCT_FORM = (By.XPATH, "//div[contains(@class,'createListing_shell')]")
PRODUCT_NAME = (By.XPATH, "//input[@name='name']")
PRODUCT_DESCRIPTION = (By.XPATH, "//textarea[@name='description']")
PRODUCT_PRICE = (By.XPATH, "//input[@name='price']")
CITY_DROPDOWN = (By.XPATH, "//form/div[3]/div[1]/button")
CITY = (By.XPATH, "//form/div[3]/div[2]/button[2]")
PRODUCT_CATEGORY_DROPDOWN = (By.XPATH, "//form/div[2]/div[2]/div[1]/button")
PRODUCT_CATEGORY = (By.XPATH, "//form/div[2]/div[2]/div[2]/button[2]")
PRODUCT_CONDITION = (By.XPATH, "//div[2]/div[contains(@class,'radioUnput_inputRegular')]")
PUBLICATION_BUTTON = (By.XPATH, "//form/button")
PUBLICATION_CARD_IN_PROFILE = (By.XPATH, "//div[contains(@class,'grid_twoColumns')]/div[1]")
