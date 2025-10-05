from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
class TestEmail:
    def test_error_email(self, driver):


        ##Тест кейс "Регистрация пользователя c email не по маске "##

        # Шаг 1 переход на главную страницу
        driver.get(RegistrationLocators.main_page)      

        # Шаг 2 клик по кнопке "Вход и регистрация"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_entrance_registration)).click()

        # Шаг 3 клик по кнопке "Нет аккаунта"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_no_account)).click()

        # Шаг 4 заполнение поля "Email"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.email)).send_keys("meetshu@wbmta")

        # Шаг 5 клик по кнопке "Создать аккаунт"
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_create_account)).click()

        # Проверяем, что под полем Email отображается сообщение «Ошибка»
        find_text=WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.error_message)).text
        assert find_text == 'Ошибка'

        # Проверяем, что поля Email, «Пароль», «Повторите пароль» выделены красным
        email_error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.email_error))
        password_error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.password_error))
        submit_password_error = WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.submit_password_error))
        print(email_error.value_of_css_property("border"))
        assert 'rgb(255, 105, 114)' in email_error.value_of_css_property("border")
        assert 'rgb(255, 105, 114)' in password_error.value_of_css_property("border")
        assert 'rgb(255, 105, 114)' in submit_password_error.value_of_css_property("border") 

        
