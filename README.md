 # Wisecow – DevOps Deployment Project

A containerized Wisecow application deployed on Kubernetes with automated CI/CD, GitHub Container Registry, and HTTPS/TLS support.

## Project Architecture

**Technologies Used**
- Docker – Application containerization
- Kubernetes – Container orchestration
- GitHub Actions – CI/CD automation
- GitHub Container Registry (GHCR) – Docker image storage
- NGINX – HTTPS reverse proxy
- TLS Secret – Secure communication
- Python – Application health checking and backup automation

## Project Implementation

### 1. Docker Containerization
- Created a Dockerfile for the Wisecow application.
- Built and published the Docker image to GHCR.

### 2. Kubernetes Deployment
- Created Kubernetes Deployment with 2 replicas.
- Configured container port 4499.
- Configured Kubernetes NodePort services.

**Application endpoints:**
- HTTP: http://localhost:30449
- HTTPS: https://localhost:30443

### 3. CI/CD with GitHub Actions
- Created an automated GitHub Actions workflow.
- Workflow triggers on pushes to the main branch.
- Builds Docker images automatically.
- Pushes images to GitHub Container Registry.
- Publishes `latest` and commit SHA image tags.

### 4. HTTPS/TLS Configuration
- Configured NGINX for HTTPS communication.
- Created a TLS Secret for certificate management.
- Exposed HTTPS through Kubernetes NodePort 30443.

Note: The project uses a self-signed certificate, so browsers may display a security warning.

### 5. Python Automation
- Application health checker: `scripts/app_health_check.py`
- Automated backup script: `scripts/automated_backup.py`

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
└── README.md
```

## Verification

Kubernetes deployment:
```bash
kubectl get deployments
kubectl get pods
kubectl get services
```

Application health check:
```bash
python scripts/app_health_check.py
```

Expected result:
```text
APPLICATION UP - HTTP 200
```

## Repository

GitHub: https://github.com/Bharath9542530187/wisecow-devops-assessment

**Project Status:** Deployment and application health check verified.
