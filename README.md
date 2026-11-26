# Flask GitHub Gists API

A containerized REST API built using Python Flask to retrieve public GitHub Gists for any GitHub username.

## Technology Stack

- Python 3.12
- Flask
- Requests
- Pytest
- Docker
- Gunicorn
- GitHub Actions

## 1. Prerequisites

Install:
- Git
- Python 3.12+
- Docker Desktop

Verify:

    git --version
    python3 --version
    docker --version

## 2. Clone the Repository

    git clone https://github.com/bikrantsahoo/flask-app-testing.git
    cd flask-app-testing

## 3. Set Up Python Environment

Create a virtual environment:

    python3 -m venv venv

Activate on macOS/Linux:

    source venv/bin/activate

Activate on Windows:

    venv\Scripts\activate

## 4. Install Dependencies

    python -m pip install --upgrade pip
    pip install -r requirements.txt

## 5. Run the Application Locally

    python app/main.py

Application URL:

    http://localhost:8080

Keep the application terminal running.

## 6. Test API Endpoints

Open another terminal.

Health check:

    curl http://localhost:8080/health

Expected response:

    {"status": "healthy"}

Retrieve GitHub Gists:

    curl http://localhost:8080/octocat

Test invalid username:

    curl -i http://localhost:8080/this-user-does-not-exist-20261126

Expected HTTP status: 404

## 7. Run Unit Tests

Stop the local application if running in the foreground.

    python -m pytest -v

Test cases:
- Health endpoint
- Successful Gists retrieval
- GitHub user not found
- GitHub API timeout

## 8. Run Using Docker

Ensure Docker Desktop is running.

Build image:

    docker build -t flask-gists-api:1.0 .

Start container:

    docker run -d --name flask-gists-api -p 8080:8080 flask-gists-api:1.0

Check container:

    docker ps

Test application:

    curl http://localhost:8080/health
    curl http://localhost:8080/octocat

View logs:

    docker logs flask-gists-api

Stop and remove container:

    docker rm -f flask-gists-api

## 9. API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Application health check |
| GET | /<username> | Retrieve public GitHub Gists |

### HTTP Status Codes

| Status | Description |
|---|---|
| 200 | Successful request |
| 404 | GitHub user not found |
| 502 | GitHub API unavailable |
| 504 | GitHub API timeout |

## 10. GitHub Actions CI/CD Pipeline

The workflow runs on:
- Push to main
- Pull requests targeting main
- Manual workflow dispatch

Pipeline stages:

1. Checkout source code
2. Set up Python
3. Install dependencies
4. Validate Python syntax
5. Run Pytest unit tests
6. Build Docker image
7. Start application container
8. Validate application readiness
9. Test API endpoints
10. Validate HTTP 404 negative scenario
11. Display logs and clean up container

The pipeline builds and tests the Docker image without publishing it to a container registry.

GitHub Actions:

https://github.com/bikrantsahoo/flask-app-testing/actions

## 11. Project Structure

    flask-app-testing/
    ├── app/
    │   ├── __init__.py
    │   └── main.py
    ├── tests/
    │   └── test_api.py
    ├── .github/
    │   └── workflows/
    │       └── ci-cd.yml
    ├── Dockerfile
    ├── .dockerignore
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## 12. Engineering Highlights

- REST API development using Flask
- GitHub REST API integration
- Exception and timeout handling
- Unit testing with Pytest and mocking
- Docker containerization
- Non-root container execution
- Docker health checks
- GitHub Actions CI/CD
- Automated integration testing

## Author

Bikrant Sahoo

GitHub: https://github.com/bikrantsahoo

Repository: https://github.com/bikrantsahoo/flask-app-testing
