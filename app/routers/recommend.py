from fastapi import APIRouter
from app.models.patient import PatientInfo, RecommendationResponse
from app.services.llm_service import get_department_recommendation

router = APIRouter()

@router.post("/recommend", response_model=RecommendationResponse)
def recommend_department(patient: PatientInfo):
    department = get_department_recommendation(
        gender=patient.gender,
        age=patient.age,
        symptoms=patient.symptoms
    )
    return RecommendationResponse(recommended_department=department)