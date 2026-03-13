from fastapi import FastAPI
from app.routers import health, items

app = FastAPI()

app.include_router(health.router)
app.include_router(items.router)