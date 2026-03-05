# Advanced API Automation Framework

A comprehensive Python-based test automation framework for testing REST APIs with advanced features including authentication, fixtures, and data generation.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Endpoints](#api-endpoints)
- [Testing](#testing)
- [Fixtures](#fixtures)
- [Contributing](#contributing)

## 🎯 Overview

This automation framework is designed to test advanced API functionalities including:
- User authentication and authorization
- User management operations
- Airport management operations
- Token-based API authentication

The framework leverages **pytest** for test execution and **requests** for HTTP operations.

## ✨ Features

- **Session-based Authentication**: Persistent admin token generation and reuse across test sessions
- **Pytest Fixtures**: Reusable test components for setup and teardown
- **Fake Data Generation**: Automatic test data generation using Faker library
- **Bearer Token Authorization**: Secure API authentication with JWT tokens
- **Fixture Cleanup**: Automatic resource cleanup after test completion
- **Environment Configuration**: Environment variable management for sensitive data
- **Timeout Handling**: Built-in request timeout handling

## 📋 Prerequisites

- **Python 3.7+**
- **pip** (Python package manager)
- **Running API Server** at `http://localhost:8000`

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd testAdvancedApi
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root:
   ```
   ADMIN_USER=admin@demo.com
   ADMIN_PASSWORD=admin123
   ```

## 📁 Project Structure

```
testAdvancedApi/
├── main.py                 # Main entry point with example API calls
├── README.md              # This file
├── requirements.txt       # Project dependencies
├── .env                   # Environment configuration (not in version control)
├── .gitignore            # Git ignore rules
└── tests/
    ├── __init__.py       # Package initialization
    ├── conftest.py       # Pytest configuration and shared fixtures
    └── __pycache__/      # Python cache directory
```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
ADMIN_USER=your_admin_email@example.com
ADMIN_PASSWORD=your_admin_password
```

### API Base URL

The base API URL is configured in `conftest.py`:
```python
BASE_URL = "http://localhost:8000"
```

To change the API endpoint, modify the `BASE_URL` variable in `conftest.py`.

## 💻 Usage

### Running the Main Script

Execute basic API operations:
```bash
python main.py
```

This script demonstrates:
- User signup/registration
- Admin login authentication
- User data creation

### Running Tests with Pytest

Run all tests:
```bash
pytest
```

Run with verbose output:
```bash
pytest -v
```

Run a specific test file:
```bash
pytest tests/conftest.py -v
```

Run tests with output:
```bash
pytest -s
```

## 🔌 API Endpoints

### Authentication Endpoints
- `POST /auth/login/` - User login
- `POST /auth/signup` - User registration

### User Management
- `POST /users/` - Create new user
- `GET /users?skip=0&limit=10` - List users with pagination

### Airport Management
- `POST /airports/` - Create airport
- `DELETE /airports/{iata_code}` - Delete airport

## 🧪 Testing

### Test Structure

Tests are organized in the `tests/` directory using pytest conventions:

```python
def test_airport(airport):
    print(airport)
```

### Running Test Suites

**All tests:**
```bash
pytest
```

**Specific test:**
```bash
pytest tests/conftest.py::test_airport -v
```

**With markers:**
```bash
pytest -m integration
```

**Coverage report:**
```bash
pytest --cov=tests
```

## 🔧 Fixtures

The framework provides several pytest fixtures in `conftest.py`:

### `admin_token` (Session Scope)
Authenticates as admin and returns access token for the entire test session.

```python
@pytest.fixture(scope="session")
def admin_token() -> str:
    # Returns JWT access token
```

### `auth_headers` (Function Scope)
Provides authorization headers with Bearer token for API requests.

```python
@pytest.fixture
def auth_headers(admin_token):
    return {"Authorization": f"Bearer {admin_token}"}
```

### `airport` (Function Scope)
Creates a test airport with random IATA code and automatically cleans up after test.

```python
@pytest.fixture
def airport(auth_headers):
    # Creates airport, yields response, then deletes it
```

### Usage Example

```python
def test_airport_creation(airport):
    assert airport['iata_code'] is not None
    assert airport['city'] == "LA PAZ"
```

## 📦 Required Dependencies

- **requests** - HTTP library for API calls
- **pytest** - Testing framework
- **faker** - Fake data generation
- **python-dotenv** - Environment variable management

Install all dependencies:
```bash
pip install requests pytest faker python-dotenv
```

## 🔐 Security Notes

- Never commit `.env` file to version control
- Store sensitive credentials in environment variables
- Use the `.gitignore` file to exclude `.env` and `.venv`
- Rotate credentials regularly

## 📝 Example Usage

### Simple API Call (main.py)
```python
def login_as_admin():
    response = requests.post(URL + AUTH_LOGIN, data=admin_data)
    return response.json()

result = login_as_admin()
```

### Test with Fixtures
```python
def test_airport(airport):
    assert 'iata_code' in airport
    assert airport['city'] == "LA PAZ"
```

## 🤝 Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🆘 Troubleshooting

### Connection Error
- Ensure API server is running on `http://localhost:8000`
- Check firewall settings

### Authentication Errors
- Verify credentials in `.env` file
- Ensure `ADMIN_USER` and `ADMIN_PASSWORD` are correct

### Import Errors
- Run `pip install -r requirements.txt`
- Activate virtual environment

## 📞 Support

For issues or questions, please open an issue in the repository or contact the development team.

---

**Last Updated:** March 5, 2026

