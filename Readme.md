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

## Test Design Approach

- in development

---

## Getting Started

- in development

### Prerequisites

- in development

### Installation

- in development

### Configuration

- in development

## Running Tests

- in development

---

## Test Markers

- in development

---
 

## Author

https://github.com/alekseyfagimovv/ — [TODO: LinkedIn / Telegram]