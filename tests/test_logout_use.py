from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
class TestLogout:
    def test_logout_use(self, driver):

        # Тест кейс "Logout пользователя"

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

        # Шаг 6 клик по кнопке "Выйти"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_exit)).click()

        # Проверяем, что отображается  кнопка "Вход и регистрация"
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance_registration)).text == "Вход и регистрация"

        