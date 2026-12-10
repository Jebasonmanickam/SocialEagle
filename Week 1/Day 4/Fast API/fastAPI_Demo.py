from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home_page():
    return {
        "message": "First FastAPI Application!"
    }

@app.get("/greet/{name}")
def greet(name: str):
    return {
        "message": f"Hello {name}! Welcoming you!"
    }
