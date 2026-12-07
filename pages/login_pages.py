from selenium.webdriver.common.by import By

class LoginPage:

    _USER_INPUT = (By.ID, "user-name")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        self.driver = driver

    def login(self, usuario, clave):

        self.driver.find_element(
            *self._USER_INPUT
        ).send_keys(usuario)

        self.driver.find_element(
            *self._PASSWORD_INPUT
        ).send_keys(clave)

        self.driver.find_element(
            *self._LOGIN_BUTTON
        ).click()

    def hay_error(self):
     try:
        self.wait.until(
            EC.visibility_of_element_located(
                self._ERROR_MESSAGE
            )
        )
        return True
     except:
        return False