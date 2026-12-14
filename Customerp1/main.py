from fastapi import FastAPI
from routers import customers

app = FastAPI()

app.include_router(customers.router)

@app.get("/")
def home():
    return{"message":"BackEndWithMe is running"}