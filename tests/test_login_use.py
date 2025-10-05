from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
class TestLogin:
    def test_login_use(self, driver):
        # Тест кейс "Login пользователя"

        # Шаг 1 переход на главную страницу
        driver.get(RegistrationLocators.main_page)  

        # Шаг 2 клик по кнопке "Вход и регистрация"    
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance_registration)).click()

        # Шаг 3 заполнение поля "Email"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.email)).send_keys("user12@mail.ru")

        # Шаг 4 заполнение поля "Пароль"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.password)).send_keys("Wlbcm@")

        # Шаг 5 клик по кнопке "Войти"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance)).click()

        # Проверяем, что отображается "аватар" пользователя и имя "User."
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.user_avatar)).is_displayed()
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.user_name)).text == "User."

