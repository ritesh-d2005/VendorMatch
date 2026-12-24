
from fastapi import FastAPI

app = FastAPI(
    title="VendorMatch API",
    description="AI-powered Procurement Intelligence System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to VendorMatch API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
