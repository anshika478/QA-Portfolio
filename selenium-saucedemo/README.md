# Selenium UI Automation – Swag Labs

Automated UI tests for https://www.saucedemo.com, written in Python with Selenium WebDriver and pytest.

## What is covered (12 tests)
| Area | Tests |
|---|---|
| Login | Valid login, locked-out user, wrong password, empty username, empty password, logout |
| Products | Sort by price (low to high) |
| Cart | Add items, remove item, cart shows added items |
| Checkout | Complete order, missing first name error |

## Framework features
- **Page Object Model** – locators and actions live in `pages/`, tests in `tests/`
- **Explicit waits** – no `time.sleep()`, so tests are fast and stable
- **Data-driven tests** – negative login cases run from one test with `@pytest.mark.parametrize`
- **Screenshot on failure** – saved automatically to `screenshots/`
- **HTML report** – generated at `reports/report.html`
- **Headless mode** – for CI pipelines

## Project structure
```
selenium-saucedemo/
├── pages/
│   ├── base_page.py        # common actions: click, type, wait
│   ├── login_page.py
│   ├── inventory_page.py
│   └── checkout_page.py    # cart + checkout pages
├── tests/
│   ├── test_login.py
│   └── test_cart_checkout.py
├── conftest.py             # browser setup, login fixture, screenshots
├── pytest.ini
└── requirements.txt
```

## How to run
Needs Python 3.9+ and Microsoft Edge (or Google Chrome).

```bash
pip install -r requirements.txt
pytest                       # runs all tests with the browser visible
HEADLESS=true pytest         # runs without opening a browser window (Mac/Linux)
set HEADLESS=true && pytest  # same, on Windows Command Prompt
BROWSER=chrome pytest        # run in Google Chrome instead of Edge
```

Open `reports/report.html` to see the results.
