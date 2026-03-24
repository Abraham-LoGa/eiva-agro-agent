from fastapi import FastAPI

app = FastAPI(
    title='EIVA Agent',
    version="1.0.0",
    description="Backend Agent"
)

@app.get("/")
def root():
    return {
        "message": "API is running 🚀"
    }

@app.get("/health")
def healt_check():
    return {
        "status": "ok",
        "message": "Application is running"
    }