from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_successful_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )
    expect(page.get_by_text("Products")).to_be_visible()


def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "wrong_password")

    login_page.expect_error(
        "Username and password do not match"
    )


def test_locked_out_user(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    login_page.expect_error(
        "Sorry, this user has been locked out."
    )


def test_empty_username(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "secret_sauce")

    login_page.expect_error(
        "Username is required"
    )


def test_empty_password(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "")

    login_page.expect_error(
        "Password is required"
    )


def test_add_product_to_cart(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.expect_cart_badge("1")


def test_product_in_cart(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(page)
    inventory_page.add_product_to_cart("Sauce Labs Backpack")
    inventory_page.open_cart()

    expect(page.get_by_text("Sauce Labs Backpack")).to_be_visible()
