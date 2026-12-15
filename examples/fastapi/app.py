import uvicorn
from dotenv import dotenv_values
from fastapi import FastAPI

settings = dotenv_values(interpolate=False)
app = FastAPI(title=settings["APP_NAME"], debug=settings["DEBUG"].strip().lower() in ("true", "1"))


@app.get("/")
def index():
    return {"app": app.title}


if __name__ == "__main__":
    uvicorn.run(app, port=int(settings["PORT"]))
