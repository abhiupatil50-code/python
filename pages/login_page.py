# from selenium.webdriver.common.by import By
#
#
# class LoginPage:
#     def __init__(self, driver):
#         self.driver = driver
#         self.username_textbox = (By.ID, "fname")
#         self.password_textbox = (By.ID, "pwd")
#         self.login_button = (By.ID, "//input[@value='Login']")
#
#     def open_page(self, url):
#         self.driver.get(url)
#
#     def enter_username(self, user_name):
#         self.driver.find_element(self.username_textbox).send_keys(user_name)
#
#     def enter_password(self, password):
#         self.driver.find_element(self.password_textbox).send_keys(password)
#
#     def click_on_login(self):

#         self.driver.find_element(self.login_button).click()
#
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.logger import logger
from utilities.scroll_util import scroll_until_element_found


class SamplePage:
    def __init__(self, driver):
        self.driver = driver

    name_input = "//input[@id='fname']"
    submit_btn = "//button[text()='Submit']"
    double_click_btn = (By.ID, "dblClkBtn")
    male_radio = "//input[@id='male']"

    def enter_name(self, text):
        element = scroll_until_element_found(self.driver, self.name_input)
        element.send_keys(text)

    def click_submit(self):
        self.driver.find_element(By.XPATH, self.submit_btn).click()

    def double_click_button(self):
        btn = self.driver.find_element(*self.double_click_btn)
        ActionChains(self.driver).double_click(btn).perform()

    def handle_alert(self):
        try:
            alert = WebDriverWait(self.driver, 3).until(EC.alert_is_present())
            logger.info(f"Alert Detected: {alert.text}")
            alert.accept()
        except:
            logger.info("No alert present to handle.")

    def select_male(self):
        self.driver.find_element(By.XPATH, self.male_radio).click()
