# FastAPI Test Framework

API test framework for the [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template).
Built with Python, pytest and requests. Designed as a portfolio project to demonstrate
a structured, maintainable approach to API testing.

---

## Tech Stack

- **Python 3.11+**
- **pytest** — test runner
- **requests** — HTTP client
- **Pydantic** — request/response schemas
- **Faker** — test data generation
- **Allure** — test reporting 
- **Docker** — environment 
- **GitHub Actions** — CI 
- **Playwright** — UI / E2E tests 

---

## Features

- Layered architecture: config → clients → fixtures → tests
- Typed API clients built on top of Pydantic schemas
- Isolated test data via factories and cleanup fixtures
- Session-scoped authentication (user / superuser tokens)
- Coverage of authentication, permissions (RBAC), and CRUD flows
- Negative and security tests: 401 / 403 / 422, IDOR, mass assignment


---

## Project Structure

    my_test_framework/
    ├── config/          # Environment settings (base URL, credentials)
    ├── models/          # Pydantic schemas for requests and responses
    ├── clients/         # HTTP clients (AuthClient, UsersClient, ItemsClient)
    ├── pages/           # Page Objects (for Playwright UI tests) [TODO]
    ├── fixtures/        # pytest fixtures: sessions, tokens, data factories
    ├── tests/           # Test modules grouped by feature
    │   ├── test_auth.py
    │   ├── test_users.py
    │   ├── test_items.py
    │   ├── test_permissions.py
    │   └── test_utils.py
    ├── utils/           # Logger, data generators (Faker wrappers)
    ├── pytest.ini       # pytest configuration
    └── README.md

---

## Test Scope

The API under test exposes the following endpoint groups:

| Group          | Endpoints                                            | Priority |
|----------------|------------------------------------------------------|----------|
| Authentication | `login/access-token`, `login/test-token`, `reset-password` | High     |
| Users          | CRUD for users, `signup`, `me`, `me/password`        | High     |
| Items          | CRUD for items (owner-based access)                  | High     |
| Private        | `private/users` (internal endpoint)                  | High     |
| Utils          | `health-check`, `test-email`                         | Low      |

For each endpoint the framework covers:

- **Functional** — happy path, validation, error handling
- **Security** — authentication, authorization (403), IDOR, mass assignment
- **Non-functional** — performance tests

### Out of Scope

- Load / stress testing  
- Frontend visuals (except Playwright smoke)

---

## Getting Started
Python QA Automation Framework (API + UI)

End-to-end test automation framework built with Python, Pytest, Playwright, and Requests. Designed with a layered architecture to validate REST API endpoints, role-based access control, security checks, and critical UI user flows.

Tech Stack

• Language: Python 3.11+
• Test Runner & Reporting: Pytest, Allure Report
• API Automation: Requests, Pydantic (schema validation), Faker
• UI Automation: Playwright (Page Object Model)
• DevOps & CI/CD: Docker, GitHub Actions

Key Features

• Layered Architecture: Clean separation between configuration, HTTP clients, page objects, fixtures, and test suites.
• API & Contract Testing: Positive/negative scenarios, status code verification, and strict JSON validation via Pydantic.
• Security & RBAC Checks: Coverage for authentication (JWT), role permissions (401/403), IDOR, and input validation (422).
• UI E2E Testing: Maintainable browser tests built on Playwright with the Page Object pattern.
• Isolated Execution: Session/function-scoped fixtures with automatic test data generation and cleanup.

Getting Started


1. Clone and install dependencies

bash
git clone https://github.com/alekseyfagimovv/aqa_python
cd aqa_python
uv add pyproject.toml
playwright install chromium

2. Run tests locally

bash
# Run all tests with Allure results
pytest --alluredir=allure-results

# Run specific suites
pytest -m api
pytest -m ui

3. Run in Docker

bash
docker build -t aqa-framework .
docker run --rm aqa-framework
 
## Author

https://github.com/alekseyfagimovv/ 
