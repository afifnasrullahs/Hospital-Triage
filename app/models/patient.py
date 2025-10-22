from pydantic import BaseModel
from typing import List

class PatientInfo(BaseModel):
    gender: str
    age: int
    symptoms: List[str]

class RecommendationResponse(BaseModel):
    recommended_department: str