import pytest

from pages.login_page import LoginPage
from test_data.login_data import (
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_LOGIN_DATA,
    LOCKED_USERNAME,
    LOCKED_PASSWORD,
    EMPTY_USERNAME,
    EMPTY_PASSWORD,
)


@pytest.mark.smoke
def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    assert "inventory" in driver.current_url


@pytest.mark.regression
@pytest.mark.parametrize(
    "username,password",
    INVALID_LOGIN_DATA,
)
def test_invalid_login(driver, username, password):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(username, password)

    error_message = login_page.get_error_message()

    assert "Username and password do not match" in error_message


@pytest.mark.regression
def test_locked_out_user(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(LOCKED_USERNAME, LOCKED_PASSWORD)

    error_message = login_page.get_error_message()

    assert "locked out" in error_message


@pytest.mark.regression
def test_empty_username(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(EMPTY_USERNAME, VALID_PASSWORD)

    error_message = login_page.get_error_message()

    assert "Username is required" in error_message


@pytest.mark.regression
def test_empty_password(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(VALID_USERNAME, EMPTY_PASSWORD)

    error_message = login_page.get_error_message()

    assert "Password is required" in error_message


@pytest.mark.regression
def test_empty_username_and_password(driver):
    login_page = LoginPage(driver)
    login_page.open()

    login_page.login(EMPTY_USERNAME, EMPTY_PASSWORD)

    error_message = login_page.get_error_message()

    assert "Username is required" in error_message