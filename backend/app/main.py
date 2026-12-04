from fastapi import FastAPI

app = FastAPI(
    title="KhanaKhazana API",
    description="Backend for KhanaKhazana food ordering platform",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to KhanaKhazana API!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }