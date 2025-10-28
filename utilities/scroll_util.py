import time
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By


def scroll_until_element_found(driver, xpath, max_scrolls=10):
    for _ in range(max_scrolls):
        try:
            element = driver.find_element(By.XPATH, xpath)
            driver.execute_script("arguments[0].scrollIntoView(true);", element)
            return element
        except NoSuchElementException:
            driver.execute_script("window.scrollBy(0, 400);")
            time.sleep(0.3)
    raise Exception(f"Element '{xpath}' not found even after scrolling")
