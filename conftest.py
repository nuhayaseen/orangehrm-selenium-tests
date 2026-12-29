import os

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "true":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.page_load_strategy = "eager"

    url = os.getenv("SELENIUM_URL")
    if url:
        # Inside Docker: use the Selenium container
        browser = webdriver.Remote(command_executor=url, options=options)
    else:
        # On your PC: use normal Chrome
        browser = webdriver.Chrome(options=options)

    yield browser
    browser.quit()