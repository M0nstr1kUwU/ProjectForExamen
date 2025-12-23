from uvicorn import run
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import os

from core.app import router

main_app = FastAPI()
main_app.include_router(router)

base_dir = os.path.dirname(os.path.abspath(__file__))
static_dir = os.path.join(base_dir, "frontend", "static")
templates_dir = os.path.join(base_dir, "frontend", "templates")

main_app.mount("/static", StaticFiles(directory=static_dir), name="static")
main_app.mount("/", StaticFiles(directory=templates_dir, html=True), name="frontend")

# if __name__ == "__main__":
#     run("main:main_app", host="localhost", port=8001)
