# DevOps Starter Project

A small end-to-end DevOps project: a Flask API that is tested, containerised,
served through Nginx and shipped by a CI/CD pipeline.

## Tech stack
- **App:** Python + Flask (served with Gunicorn)
- **Containers:** Docker, Docker Compose
- **Reverse proxy:** Nginx
- **CI/CD:** GitHub Actions (lint -> test -> build -> push to GHCR)

## Project structure
```
app/                 Flask app + requirements
tests/               pytest tests
nginx/nginx.conf     Reverse proxy config
Dockerfile           Production image (non-root, healthcheck)
docker-compose.yml   App + Nginx
.github/workflows/   CI/CD pipeline
Makefile             Shortcuts
```

## Run locally
```bash
make install && make test   # install deps, run tests
make run                    # http://localhost:5000
```

## Run with Docker
```bash
make up                     # http://localhost
curl localhost/health
make down
```

## CI/CD flow
1. Push / PR to `main` -> flake8 lint + pytest
2. If tests pass on `main` -> Docker image built and pushed to
   `ghcr.io/<your-username>/<repo>:latest` and `:<commit-sha>`

## Ideas to extend (next steps)
- Deploy to an AWS EC2 / any VPS with an SSH step in GitHub Actions
- Add Prometheus + Grafana for monitoring
- Write Terraform to create the server
- Move to Kubernetes (kind / minikube)
