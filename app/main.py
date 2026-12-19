"""Small FastAPI app used to demonstrate Docker + CI/CD."""
from fastapi import FastAPI

app = FastAPI(title="Dockerized CI/CD Demo")


@app.get("/")
def root():
    return {"message": "Hello from a Docker container"}


@app.get("/health")
def health():
    return {"status": "ok"}
