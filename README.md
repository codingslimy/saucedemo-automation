# SauceDemo Automation - Selenium + Pytest + POM

Automated E2E testing for https://www.saucedemo.com/ using Selenium WebDriver, Pytest and Page Object Model.

## Tech Stack
- Python, Selenium WebDriver
- Pytest, Pytest-HTML
- Page Object Model (POM)
- Data-Driven Testing with @pytest.mark.parametrize

## Project Structure
- pages/login_page.py
- pages/inventory_page.py
- pages/cart_page.py
- pages/checkout_page.py
- conftest.py
- test_day1.py - test_day7.py
- report.html

## Test Coverage
- Day 1: Login + First Automation
- Day 2: Locators + Explicit Waits
- Day 3: Pytest - 5 Tests
- Day 4: Full Checkout E2E + Negative Test
- Day 5: POM Refactor
- Day 6: Data-Driven - 7 Tests with Different Users
- Day 7: Pytest Fixtures (conftest.py)

## How to Run
```bash
pip install selenium pytest pytest-html
pytest -v -s