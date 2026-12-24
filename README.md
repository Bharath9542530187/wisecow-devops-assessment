 # Wisecow – Kubernetes Deployment and DevOps Automation

## Project Overview

This project focuses on containerizing the Wisecow application and deploying it on Kubernetes. I used Docker to package the application, Kubernetes to manage its deployment, and GitHub Actions to automate Docker image builds and publishing.

I also configured HTTPS access and developed Python scripts for application health checking and automated project backups.

## Architecture and Workflow

1. The Wisecow application is packaged into a Docker image.
2. GitHub Actions builds the image whenever changes are pushed to the `main` branch.
3. The workflow publishes the image to GitHub Container Registry (GHCR).
4. Kubernetes uses the published image to run the application with two replicas.
5. Kubernetes NodePort services provide HTTP and HTTPS access.
6. Python scripts perform application health checks and create ZIP backups of the project.

## Technologies Used

- **Docker:** Containerizing the Wisecow application.
- **Kubernetes:** Deploying and managing application replicas.
- **GitHub Actions:** Automating image builds and publishing.
- **GitHub Container Registry:** Storing Docker images.
- **NGINX:** Handling HTTPS communication.
- **Python:** Application health checking and backup automation.

## Implementation Details

### 1. Docker Containerization

Created a Dockerfile to package the Wisecow application and its required dependencies.

The Docker image is published to:

`ghcr.io/bharath9542530187/wisecow-app:latest`

### 2. Kubernetes Deployment

Created a Kubernetes Deployment with two application replicas.

- Configured the application container port as `4499`.
- Used `imagePullPolicy: Always` to pull the latest image.
- Exposed the application using NodePort services.

**Application endpoints:**

- HTTP: http://localhost:30449
- HTTPS: https://localhost:30443

### 3. GitHub Actions – CI Pipeline

Created a workflow at `.github/workflows/docker-build.yml`.

The workflow:

- Triggers when code is pushed to the `main` branch.
- Builds the Docker image.
- Authenticates with GitHub Container Registry using `GITHUB_TOKEN`.
- Pushes two image tags: `latest` and the Git commit SHA.

This automates the image build and publishing process.

### 4. HTTPS/TLS Configuration

Configured HTTPS access for the application through NGINX and a Kubernetes TLS Secret.

The HTTPS endpoint was tested successfully. The project uses a self-signed certificate, so browser certificate warnings are expected.

### 5. Python Automation

**Application Health Checker – `scripts/app_health_check.py`**

Checks whether the application is reachable and reports its HTTP response status.

Verified result:

`APPLICATION UP - HTTP 200`

**Automated Backup – `scripts/automated_backup.py`**

Creates a timestamped ZIP archive of the project files inside the `backups/` directory. Excludes unnecessary folders such as `.git`, `backups`, `__pycache__`, and `tls`.

## Project Structure

```text
wisecow/
├── .github/
│   └── workflows/
│       └── docker-build.yml
├── kubernetes/
│   └── deployment.yaml
├── scripts/
│   ├── app_health_check.py
│   └── automated_backup.py
├── Dockerfile
├── .dockerignore
├── .gitignore
└── wisecow.sh
```

## Verification Commands

Check Kubernetes resources:

```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

Check application health:

```bash
python scripts/app_health_check.py
```

Create a project backup:

```bash
python scripts/automated_backup.py
```

## Project Status

- Docker image build and GHCR publishing configured.
- Kubernetes deployment with two replicas verified.
- HTTP and HTTPS endpoints tested.
- GitHub Actions image build and publishing workflow configured.
- Python application health checker tested successfully.
- Local ZIP backup generation tested successfully.

## Repository

GitHub: https://github.com/Bharath9542530187/wisecow-devops-assessment
