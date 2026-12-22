# DevOps Journey Project

A Flask application developed as part of the **DevOps Mastery Challenge** to demonstrate end-to-end DevOps practices, including Git, Docker, Redis, Jenkins, CI/CD automation, Infrastructure as Code, and monitoring.

## Project Overview

This project demonstrates the implementation of a complete DevOps workflow, starting from application development and containerization to automated CI/CD deployment, infrastructure provisioning, and monitoring.

The project uses AWS EC2 as the deployment environment and integrates several DevOps tools to automate and manage the application lifecycle.

## Features

- Flask web application with multiple REST endpoints.
- Unit testing using pytest.
- Docker multi-stage build for optimized image creation.
- Redis integration using Docker networking and named volumes.
- Jenkins pipeline for automated testing and Docker image deployment.
- GitHub webhook integration for automatic pipeline triggering.
- AWS infrastructure provisioning using Terraform.
- Reusable Terraform module for infrastructure resources.
- Remote Terraform state management using Amazon S3.
- Infrastructure lifecycle management using Terraform.
- Prometheus for metrics collection.
- Node Exporter for host-level metrics.
- cAdvisor for container-level metrics.
- Alertmanager for alert management.
- Grafana dashboards for infrastructure and container monitoring.

## Project Structure

```text
devops-mastery-project/
│
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── Jenkinsfile
├── .gitignore
├── README.md
│
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   ├── outputs.tf
│   ├── backend.tf
│   ├── terraform.tfvars.example
│   │
│   └── modules/
│       └── app-infrastructure/
│           ├── main.tf
│           ├── variables.tf
│           └── outputs.tf
│
└── monitoring/
    ├── docker-compose.yml
    ├── prometheus.yml
    ├── alert.rules.yml
    ├── alertmanager.yml
    ├── .env.example
    │
    └── grafana/
        ├── provisioning/
        │   ├── datasources/
        │   │   └── prometheus.yml
        │   └── dashboards/
        │       └── dashboards.yml
        │
        └── dashboards/
            └── devops-journey.json
```

## Technologies Used

| Category               | Technologies           |
| ---------------------- | ---------------------- |
| Programming            | Python, Flask          |
| Testing                | Pytest                 |
| Version Control        | Git, GitHub            |
| Containerization       | Docker, Docker Compose |
| CI/CD                  | Jenkins                |
| Container Registry     | Docker Hub             |
| Cloud Platform         | AWS EC2, VPC, S3       |
| Infrastructure as Code | Terraform              |
| Metrics Collection     | Prometheus             |
| Host Monitoring        | Node Exporter          |
| Container Monitoring   | cAdvisor               |
| Alert Management       | Alertmanager           |
| Visualization          | Grafana                |

## Application Endpoints

| Endpoint  | Description                  |
| --------- | ---------------------------- |
| `/`       | Displays the welcome message |
| `/health` | Checks application health    |
| `/about`  | Displays project information |
| `/visits` | Tracks visits using Redis    |

## Phase 1: Application Development and Git

A Flask application was developed with multiple endpoints to demonstrate application functionality.

Unit tests were implemented using pytest to verify the application endpoints and functionality.

Git and GitHub were used for source-code management and version control.

## Phase 2: Docker Containerization

The Flask application was containerized using Docker.

A multi-stage Dockerfile was implemented to optimize the container image.

Redis was integrated with the application using Docker networking and a named volume for persistent data storage.

Build the Docker image:

```bash
docker build -t Anoop71792/devops-app:1.0 .
```

Create the Docker network:

```bash
docker network create app-net
```

The Flask application and Redis communicate through the `app-net` bridge network.

## Phase 3: Jenkins CI/CD Automation

Jenkins was configured to automate the application build and deployment workflow.

The Jenkins pipeline contains the following stages:

1. **Checkout:** Retrieves the source code from GitHub.
2. **Test:** Installs Python dependencies and executes pytest.
3. **Build:** Builds the Docker image.
4. **Push:** Authenticates with Docker Hub and pushes the versioned and latest images.

GitHub webhook integration enables automatic pipeline triggering when changes are pushed to the configured repository branch.

### CI/CD Verification

The pipeline was successfully tested with:

- Python 3.10 test job passing.
- Python 3.12 test job passing.
- Docker image deployment succeeding.

## Phase 4: Docker Image Deployment

Docker images are published to Docker Hub.

**Docker Hub Repository:**

`anooph2004/devops-app`

The pipeline publishes images using the Jenkins build number and the `latest` tag.

## Phase 5: Infrastructure as Code with Terraform

Terraform was implemented to provision and manage AWS infrastructure through configuration files.

### Infrastructure Components

The Terraform configuration provisions the following AWS resources:

- Amazon VPC.
- Public subnet.
- Internet Gateway.
- Route table and route table association.
- Security group.
- EC2 instance.

### Terraform Configuration Structure

The Terraform root configuration is organized into:

- `main.tf` – Main infrastructure configuration.
- `variables.tf` – Input variable definitions.
- `outputs.tf` – Infrastructure output values.
- `backend.tf` – Remote state backend configuration.

A reusable module is maintained under:

`terraform/modules/app-infrastructure/`

This module separates infrastructure resource definitions from the root configuration and supports reusable infrastructure provisioning.

### Remote State Management

Amazon S3 is configured as the Terraform remote backend.

The backend stores Terraform state remotely, allowing infrastructure state to persist independently of the EC2 instance used for administration.

The configuration uses:

- S3 bucket for remote state storage.
- Dedicated state key for the project.
- AWS region `ap-south-1`.
- Server-side encryption.
- S3 lockfile-based state locking using `use_lockfile`.

### Infrastructure Lifecycle Management

Terraform was used to:

- Initialize the configuration.
- Validate the configuration.
- Generate execution plans.
- Provision AWS infrastructure.
- Update infrastructure resources.
- Destroy provisioned infrastructure when required.

AWS authentication was configured through an EC2 IAM role rather than hardcoding AWS access keys in Terraform files.

## Phase 6: Monitoring and Observability

A monitoring stack was implemented using Prometheus, Grafana, Alertmanager, Node Exporter, and cAdvisor.

Docker Compose was used to deploy and manage the monitoring services.

### Monitoring Architecture

The monitoring stack consists of:

| Component     | Purpose                               |
| ------------- | ------------------------------------- |
| Prometheus    | Collects and stores metrics           |
| Node Exporter | Exposes host-level system metrics     |
| cAdvisor      | Collects container-level metrics      |
| Alertmanager  | Handles and manages alerts            |
| Grafana       | Visualizes metrics through dashboards |

### Prometheus Configuration

Prometheus is configured using `prometheus.yml`.

The configured scrape targets include:

- Prometheus.
- Node Exporter.
- cAdvisor.
- Alertmanager.

The scrape and evaluation interval is configured to 15 seconds.

### Alert Rules

Alert rules are maintained in `alert.rules.yml`.

The implemented rules include:

**HighCPUUsage**

Triggers when average host CPU usage exceeds 70% for 30 seconds.

**InstanceDown**

Triggers when a monitored target becomes unavailable for 30 seconds.

Alertmanager is configured through `alertmanager.yml` to receive and manage Prometheus alerts.

### Grafana Dashboard

Grafana is configured with automatic Prometheus datasource provisioning.

A custom dashboard named **DevOps Journey - Anoop H** was created.

The dashboard includes:

- Host CPU Usage (%).
- Host Memory Usage (%).
- Active Container Count.
- Host Uptime.

Dashboard provisioning is configured through the Grafana provisioning directory.

### Monitoring Deployment

The monitoring services are defined in:

`monitoring/docker-compose.yml`

Prometheus, Alertmanager, and Grafana are bound to localhost ports for restricted access.

The monitoring stack was deployed and verified, including service health, Prometheus readiness, target status, and Grafana API availability.

## Docker Hub

Docker images are published to:

`anooph2004/devops-app`

Available tags include:

- Jenkins build-number tags.
- `latest`.

## Testing

Run the application tests using:

```bash
pytest -v
```

## Terraform Validation

From the Terraform directory:

```bash
terraform fmt -recursive
terraform init
terraform validate
terraform plan
```

Use the appropriate AWS credentials and backend configuration before provisioning infrastructure.

## Monitoring Deployment

Navigate to the monitoring directory:

```bash
cd monitoring
```

Create the environment file from the example:

```bash
cp .env.example .env
```

Set a strong Grafana administrator password in `.env`.

Start the monitoring stack:

```bash
docker compose up -d
```

Check running services:

```bash
docker compose ps
```

View service logs:

```bash
docker compose logs -f
```

Monitoring services:

| Service      | Port |
| ------------ | ---- |
| Prometheus   | 9090 |
| Alertmanager | 9093 |
| Grafana      | 3000 |

The services are configured for localhost access. Remote access should be performed through an SSH tunnel rather than exposing the monitoring ports publicly.

## Security Considerations

- AWS permissions are managed through IAM roles.
- AWS access keys and secret credentials are not hardcoded in Terraform configurations.
- Terraform state is stored remotely in Amazon S3.
- Sensitive Terraform variable files are excluded from Git.
- Monitoring environment secrets are stored in `.env`, not committed to Git.
- Monitoring interfaces are restricted to localhost access.

## Author

**Anoop H**

DevOps Mastery Challenge Project
