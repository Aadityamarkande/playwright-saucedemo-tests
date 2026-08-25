from playwright.sync_api import Page, expect


def test_saucedemo_purchase_flow(page: Page):
    # Open SauceDemo
    page.goto("https://www.saucedemo.com/")

    # Login
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()

    # Verify products page
    expect(page.locator(".title")).to_have_text("Products")

    # Add product to cart
    page.locator("#add-to-cart-sauce-labs-backpack").click()

    # Verify cart count
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    # Open cart
    page.locator(".shopping_cart_link").click()

    # Verify product is in cart
    expect(page.locator(".inventory_item_name")).to_have_text(
        "Sauce Labs Backpack"
    )

    # Checkout
    page.locator("#checkout").click()

    # Enter customer information
    page.locator("#first-name").fill("Aaditya")
    page.locator("#last-name").fill("Markande")
    page.locator("#postal-code").fill("450001")

    page.locator("#continue").click()

    # Verify checkout page
    expect(page.locator(".title")).to_have_text("Checkout: Overview")

    # Complete purchase
    page.locator("#finish").click()

    # Verify successful order
    expect(page.locator(".complete-header")).to_have_text(
        "Thank you for your order!"
    )