
from fastapi import FastAPI

from app.routes import users, chat

app = FastAPI()

app.include_router(users.router)
app.include_router(chat.router)

@app.get("/")
def home():
    return {"message": "AI Backend Platform Running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}