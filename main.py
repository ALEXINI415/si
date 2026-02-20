from fastapi import FastAPI
from app.api.routes import users, auth
from app.core.logger import setup_logging

setup_logging()

app = FastAPI(title="Enterprise Secure API", version="1.0.0")

app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
