from locators import (
    REGISTARTION_BUTTON, 
    PROFILE_NAME,
    PROFILE_AVATAR,
    LOGOUT_BUTTON
    )
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

class TestLogin:
    def test_login(self, login_user):

        assert login_user.find_element(*PROFILE_NAME).text == "User."
        assert login_user.find_element(*PROFILE_AVATAR).is_displayed()
        
    def test_logout(self, driver, login_user):

        #логаут
        WebDriverWait(driver,3).until(expected_conditions.visibility_of_element_located(LOGOUT_BUTTON))
        login_user.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver, 3).until(expected_conditions.invisibility_of_element_located(LOGOUT_BUTTON))

        assert login_user.find_element(*REGISTARTION_BUTTON).is_displayed()
        assert not login_user.find_elements(*PROFILE_NAME)
        assert not login_user.find_elements(*PROFILE_AVATAR)
