import pytest
import time
from selenium import webdriver
from selenium.common import NoSuchElementException, UnexpectedAlertPresentException
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import logging

# from pages.login_page import LoginPage

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
handler = logging.StreamHandler()
formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


@pytest.fixture()
def driver():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.implicitly_wait(60)
    return driver


def test_login(driver):
    driver.get("https://artoftesting.com/samplesiteforselenium")
    driver.maximize_window()
    time.sleep(10)
    # driver.execute_script("window.open('');")
    # driver.switch_to.window(driver.window_handles[-1])
    # driver.get("https://artoftesting.com/samplesiteforselenium")
    element = scroll_until_element_found(driver, "//input[@id='fname']")
    element.send_keys("entering the text")
    driver.find_element(By.XPATH, "//button[text()='Submit']").click()
    element1 = driver.find_element(By.ID, "dblClkBtn")
    try:
        ActionChains(driver).move_to_element(element1).double_click().perform()
        time.sleep(10)
    except UnexpectedAlertPresentException:
        # Handle the unexpected alert
        alert = driver.switch_to.alert
        logger.info(f"Unexpected alert detected: {alert.text}")
        alert.accept()  # or alert.dismiss()

    # male = driver.find_element(By.XPATH, "//form/input[@id='male']")
    # male.click()
    # time.sleep(10)


def test_window_handles(driver):
    driver.get("https://artoftesting.com/samplesiteforselenium")
    driver.maximize_window()
    time.sleep(10)
    driver.execute_script("window.open('');")
    driver.switch_to.window(driver.window_handles[-1])
    driver.get("https://artoftesting.com/samplesiteforselenium")


def scroll_until_element_found(driver, xpath, max_scrolls=10):
    """Scrolls until the element is found or max_scrolls reached."""
    for i in range(max_scrolls):
        try:
            element = driver.find_element(By.XPATH, xpath)
            driver.execute_script("arguments[0].scrollIntoView(true);", element)
            return element  # ✅ Element found
        except NoSuchElementException:
            driver.execute_script("window.scrollBy(0, 500);")  # scroll down
            time.sleep(0.5)
    raise Exception(f"Element not found after {max_scrolls} scrolls")
