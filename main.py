from fastapi import FastAPI
from routes import users
from db import Base, engine
from models import *
import uvicorn

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Medium Clone API",
    description="A backend clone of the Medium platform, built with FastAPI.",
)

app.include_router(
    users.router, 
    prefix="/api/v1/auth", 
    tags=["Authentication"] 
)

@app.get("/", tags=["Root"])
def read_root():
    """
    A welcome message to confirm that the API is up and running.
    """
    return {"message": "Welcome to the Medium Clone API!"}

if __name__ == "__main__":
    
    uvicorn.run(app, host="127.0.0.1", port=8002)