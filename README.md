# DevOps Journey Project

A Flask application developed as part of the DevOps Mastery Challenge to demonstrate Git, Docker, Redis, Jenkins, and CI/CD automation.

## Features

- Home endpoint (`/`) displays a welcome message.
- Health endpoint (`/health`) returns application health status.
- About endpoint (`/about`) returns project and owner information.
- Visits endpoint (`/visits`) tracks visits using Redis.
- Unit tests written using pytest.
- Docker multi-stage build for optimized image creation.
- Redis integration using Docker networking and named volumes.
- Jenkins pipeline for automated testing and Docker image deployment.
- GitHub webhook integration for automatic pipeline triggering.

## Project Structure

```text
devops-mastery-project/
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── Jenkinsfile
├── .gitignore
└── README.md
```

## Technologies Used

- Python and Flask
- Pytest
- Redis
- Docker and Docker Compose
- Jenkins
- Git and GitHub
- AWS EC2
- Docker Hub

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Displays the welcome message |
| `/health` | Checks application health |
| `/about` | Displays project information |
| `/visits` | Tracks visits using Redis |

## Docker Setup

Build the Docker image:

```bash
docker build -t Anoop71792/devops-app:1.0 .
```

Create the Docker network:

```bash
docker network create app-net
```

The application and Redis containers communicate through the `app-net` bridge network. Redis uses a named volume (`redis-data`) for persistent storage.

## CI/CD Pipeline

Jenkins automates the following stages:

1. **Checkout:** Retrieves source code from GitHub.
2. **Test:** Installs Python dependencies and executes pytest.
3. **Build:** Builds the Docker image.
4. **Push:** Authenticates with Docker Hub and pushes the versioned and latest images.

GitHub webhooks trigger the Jenkins pipeline automatically when changes are pushed to the configured branch.

## Docker Hub

Docker images are published to:

`anooph2004/devops-app`

Available tags include the Jenkins build number and `latest`.

## Testing

Run the application tests using:

```bash
pytest -v
```

## Author

**Anoop H**

DevOps Mastery Challenge Project
