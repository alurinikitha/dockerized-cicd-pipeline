# Dockerized Application CI/CD Pipeline

A FastAPI application containerised with Docker, with a GitHub Actions
pipeline that installs dependencies, checks the app and builds the Docker
image on every push.

## Tech stack
Docker · GitHub Actions · CI/CD · Linux · Git · Python · FastAPI

## Run with Docker
```bash
docker build -t dockerized-cicd-pipeline .
docker run -p 8000:8000 dockerized-cicd-pipeline
```
Open http://127.0.0.1:8000 and http://127.0.0.1:8000/health

## CI pipeline
Every push to `main` triggers `.github/workflows/ci.yml`:
checkout → Python setup → install dependencies → import check → Docker build.

## Interview notes (prepare these)
- Why Docker? Same environment everywhere: "works on my machine" problem solved.
- What is CI? Every push is automatically built and checked, so errors are caught early.
- Dockerfile layers: base image, workdir, copy requirements first (cache), copy code, CMD.
- Next step in production: push image to a registry and deploy to AWS.
