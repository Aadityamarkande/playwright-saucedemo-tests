# Playwright SauceDemo Automation

UI automation testing project built using Python, Playwright, and Pytest.

## Tech Stack

- Python
- Playwright
- Pytest

## Test Scenario

The automation validates a complete SauceDemo purchase flow:

1. Open SauceDemo
2. Login with valid credentials
3. Verify Products page
4. Add Sauce Labs Backpack to cart
5. Verify cart item
6. Proceed to checkout
7. Enter customer information
8. Verify checkout overview
9. Complete the purchase
10. Verify successful order confirmation

## Setup

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
playwright install