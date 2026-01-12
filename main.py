from fastapi import FastAPI
import pandas as pd
import uvicorn
from config.database import SessionLocal 
from router import ingest
app = FastAPI(
    title="Performance Predictor"
)

app.include_router(ingest.router)

session = SessionLocal()
    

if __name__ == "__main__":
    uvicorn.run(port=8000,reload=True,app="main:app",host="0.0.0.0")