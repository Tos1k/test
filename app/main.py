import typing
from typing import List

from fastapi import Body, FastAPI, Path
from fastapi.responses import FileResponse, HTMLResponse

from app.models import User

app = FastAPI()


@app.get("/")
async def root():
    return FileResponse("index.html")


@app.get("/custom")
async def custom():
    return {"message": "custom message"}


@app.post("/calculate")
async def calculate(data: dict = Body(...)):
    num1 = data["num1"]
    num2 = data["num2"]
    return {"result": num1 + num2}


test_user = {
    "name": "John Doe",
    "id": 1
}

user_1 = User(name="John Doe", id=1)


@app.get("/users")
async def get_user():
    return user_1
