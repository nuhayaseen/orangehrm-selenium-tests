import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE = "https://opensource-demo.orangehrmlive.com/web/index.php"
LOGIN_URL = BASE + "/auth/login"
DASHBOARD_URL = BASE + "/dashboard/index"


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("HEADLESS") == "true":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()

def wait(driver):
    return WebDriverWait(driver, 20)


def open_page(driver, url):
    for attempt in range(3):
        try:
            driver.get(url)
            return
        except Exception:
            if attempt == 2:
                raise


def login(driver, user="Admin", pwd="admin123"):
    open_page(driver, LOGIN_URL)
    wait(driver).until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys(user)
    driver.find_element(By.NAME, "password").send_keys(pwd)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


# ---------- Login page ----------
def test_tc01_valid_login(driver):
    login(driver)
    wait(driver).until(EC.url_contains("dashboard"))
    assert "dashboard" in driver.current_url


def test_tc02_invalid_password(driver):
    login(driver, pwd="wrong")
    msg = wait(driver).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text"))).text
    assert "Invalid credentials" in msg


def test_tc03_invalid_username(driver):
    login(driver, user="wrong")
    msg = wait(driver).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text"))).text
    assert "Invalid credentials" in msg


def test_tc04_empty_fields(driver):
    open_page(driver, LOGIN_URL)
    wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()
    errors = wait(driver).until(
        EC.visibility_of_all_elements_located((By.CSS_SELECTOR, ".oxd-input-field-error-message")))
    assert len(errors) == 2
    assert all(e.text == "Required" for e in errors)


def test_tc05_password_masked(driver):
    open_page(driver, LOGIN_URL)
    field = wait(driver).until(EC.visibility_of_element_located((By.NAME, "password")))
    assert field.get_attribute("type") == "password"


def test_tc06_forgot_password_link(driver):
    open_page(driver, LOGIN_URL)
    wait(driver).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".orangehrm-login-forgot-header"))).click()
    wait(driver).until(EC.url_contains("requestPasswordResetCode"))
    assert "requestPasswordResetCode" in driver.current_url


# ---------- Dashboard ----------
def test_tc07_dashboard_heading(driver):
    login(driver)
    heading = wait(driver).until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
    assert heading.is_displayed()


def test_tc08_dashboard_widgets(driver):
    login(driver)
    for title in ["Time at Work", "My Actions", "Quick Launch"]:
        widget = wait(driver).until(
            EC.visibility_of_element_located((By.XPATH, f"//p[text()='{title}']")))
        assert widget.is_displayed()


def test_tc09_sidebar_navigation(driver):
    login(driver)
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//span[text()='PIM']"))).click()
    wait(driver).until(EC.url_contains("pim"))
    assert "pim" in driver.current_url


def test_tc10_logout(driver):
    login(driver)
    wait(driver).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".oxd-userdropdown-tab"))).click()
    wait(driver).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']"))).click()
    wait(driver).until(EC.url_contains("auth/login"))
    assert "auth/login" in driver.current_url


def test_tc11_dashboard_without_login(driver):
    open_page(driver, DASHBOARD_URL)
    wait(driver).until(EC.url_contains("auth/login"))
    assert "auth/login" in driver.current_url