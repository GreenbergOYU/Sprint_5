import time
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from locators.registration_locators import RegistrationLocators
from selenium.webdriver.support import expected_conditions as EC
class TestCreateAd:
    def test_create_ad_not_authorizaition(self, driver):

        # Тест кейс "Создание объявления неавторизованным пользователем"

        # Шаг 1 переход на главную страницу
        driver.get(RegistrationLocators.main_page)  

        # Шаг 2 клик на кнопку "Разместить объявление"  
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.button_put_ad)).click()

        # Проверяем, что отображается модальное окно 
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.modal_window))

        # Проверяем заголовок в модальном окне "Чтобы разместить объявление, авторизуйтесь"
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(RegistrationLocators.heading))



