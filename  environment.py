from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import logging

def before_all(context):
    # Setup logger
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s [%(levelname)s] %(message)s")

def before_scenario(context, scenario):
    options = Options()
    options.add_argument("--start-maximized")
    # Create driver instance
    context.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    logging.info(f"🚀 Browser launched for scenario: {scenario.name}")

def after_scenario(context, scenario):
    # Teardown driver
    if hasattr(context, "driver"):
        context.driver.quit()
        logging.info(f"🧹 Browser closed after scenario: {scenario.name}")
