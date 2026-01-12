import pandas as pd
from fastapi import APIRouter,Depends
from schemas.schema import StudentBase
from training.train import pipeline
router = APIRouter(
    tags = ["Ingest Data"]
)

@router.post("/ingest")
async def predict_score(student:StudentBase = Depends()):
    student_data = student.model_dump()

    data = pd.DataFrame([student_data])
    

    result = pipeline.predict(data)

    return result[0]
    
