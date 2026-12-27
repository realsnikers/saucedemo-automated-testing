# SauceDemo Automated UI Testing

## Project Overview

This project contains an automated UI test suite for the [SauceDemo](https://www.saucedemo.com/) demo website.

The tests were written using Python, Playwright and Pytest. The main goal is to verify login functionality and basic shopping cart operations.

## Technologies Used

- Python 3.14
- Playwright
- Pytest
- pytest-html
- Visual Studio Code

## Project Structure

```text
SauceDemo_Automation/
├── pages/
│   ├── login_page.py
│   └── inventory_page.py
├── test_login.py
├── report.html
└── README.md
```

## Automated Test Scenarios

The project includes 7 automated test cases:

1. Successful login with valid credentials.
2. Login with an incorrect password.
3. Login with a locked-out user.
4. Login with an empty username.
5. Login with an empty password.
6. Add a product to the shopping cart.
7. Verify that the product is displayed in the shopping cart.

## Page Object Model

The project uses the Page Object Model (POM) to separate page-related actions from test logic.

- `LoginPage` — handles login actions and error messages.
- `InventoryPage` — handles product selection and shopping cart actions.

## Test Results

- Total automated tests: 7
- Passed: 7
- Failed: 0

Tests were executed multiple times to check stability.

An HTML test report is available in `report.html`.

## How to Run the Tests

1. Clone the repository.
2. Install dependencies:

```bash
pip install pytest-playwright pytest-html
```

3. Install Playwright browsers:

```bash
playwright install
```

4. Run the tests:

```bash
pytest -v
```

5. Generate an HTML report:

```bash
pytest -v --html=report.html --self-contained-html
```
## Internship

This project was built during the remote [QA internship](https://www.skill-me-intern.in/internships/software-testing-qa?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe QA internship](https://img.shields.io/static/v1?label=SkillMe&message=QA%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3159)

**Verified Proof of Work:**  
https://www.skill-me-intern.in/portfolio.html?student_id=3159

## Author

Oleksandr Mamchur

Manual QA / Test Automation Practice Project
