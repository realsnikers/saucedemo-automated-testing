# Final QA Summary Report

## 1. Project Overview

**Project:** SauceDemo QA Testing  
**Application under UI testing:** https://www.saucedemo.com/  
**UI automation:** Python, pytest, Playwright  
**API automation:** Python, pytest, requests  
**CI:** GitHub Actions  
**Repository:** https://github.com/realsnikers/saucedemo-automated-testing

## 2. Manual Testing Results

A total of 18 original manual test cases were executed during Week 1.

| Metric | Result |
|---|---:|
| Total manual test cases | 18 |
| Passed | 17 |
| Failed | 1 |
| Pass rate | 94.4% |

The failed scenario was `CHECKOUT-TC-02` — checkout with invalid data (`1, 1, 1`). The application accepted numeric values in the First Name, Last Name, and ZIP/Postal Code fields and allowed the order to continue.

## 3. Automation Results

### UI Automation — SauceDemo

Seven UI tests are included in the automated suite:

- Successful login
- Invalid login
- Locked-out user
- Empty username
- Empty password
- Add product to cart
- Verify product in cart

The latest confirmed combined GitHub Actions run completed with **14 passed** tests.

### API Automation — JSONPlaceholder

Seven API tests are included in the suite. They cover:

- Retrieve a single post
- Retrieve all posts
- Retrieve a user
- Retrieve comments for a post
- Create a post
- Request a non-existent post
- Check response time

**Important scope note:** The API tests use JSONPlaceholder (`https://jsonplaceholder.typicode.com/`), a separate public demo API. They are not SauceDemo API tests and are not counted as automation coverage of the original 18 SauceDemo manual test cases. During exploration, no suitable functional SauceDemo API endpoints were identified for the core user flows.

## 4. Automation Coverage of Original Manual Test Cases

According to the Test Coverage Report:

| Status | Count |
|---|---:|
| Fully automated UI cases | 4 |
| Partially automated UI cases | 1 |
| Manual-only cases | 13 |
| Total original cases | 18 |

- **Full automation coverage:** 4/18 = 22.2%
- **Coverage including the partially automated case:** 5/18 = 27.8%

The seven API tests are excluded from these percentages because they target a separate API.

## 5. Defects Identified

Six defects were documented during Week 2:

1. Numeric values accepted in checkout name fields.
2. Duplicate cards displayed during lazy loading.
3. Lazy loading continues indefinitely while scrolling.
4. Checkout can be completed with an empty cart.
5. Code-like text displayed as a product name.
6. Code-like text displayed in a product description.

The current resolution status of these defects has not been re-verified for this summary. Refer to the Jira project and Week 2 bug reports for their latest statuses.

## 6. CI Pipeline

GitHub Actions is configured to run the UI and API pytest suites on pushes and pull requests targeting `main`.

The workflow:
1. Checks out the repository.
2. Sets up Python.
3. Installs dependencies from `requirements.txt`.
4. Installs the Chromium browser for Playwright.
5. Runs the UI and API tests together.
6. Uploads the HTML test report as a workflow artifact.

**Latest confirmed result:** 14 passed.

A deliberate CI failure demonstration and successful recovery should be recorded here only after both have been verified in GitHub Actions.

## 7. Known Gaps and Limitations

- Most original SauceDemo scenarios are still manual-only.
- Checkout, sorting, PDF generation, cart removal, and cart persistence are not covered by the current UI automation suite.
- One original cart scenario is only partially automated.
- The API suite tests JSONPlaceholder, not SauceDemo's backend.
- Defect resolution statuses require confirmation in Jira.
- The current automated suite does not provide full regression coverage of all 18 original manual test cases.

## 8. Conclusion

The project combines manual functional testing, defect documentation, UI automation, API test practice, test coverage tracking, and a GitHub Actions CI workflow. The latest confirmed CI run passed all 14 automated tests. The coverage report makes the remaining manual testing scope visible and identifies areas for future automation.
