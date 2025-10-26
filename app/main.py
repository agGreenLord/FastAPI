from fastapi import FastAPI

from app.logger import logger

app = FastAPI()


@app.get("/")
async def root():
    logger.info("Handling request to root endpoint")
    return {"message": "Привет, это начало проекта"}


@app.get("/custom")
async def custom_root():
    return {"message": "Это кастомное сообщение"}
