import google.generativeai as genai
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

# Konfigurasi Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

def get_department_recommendation(gender: str, age: int, symptoms: list) -> str:
    # Prompt template dengan LangChain
    template = PromptTemplate(
        input_variables=["gender", "age", "symptoms"],
        template=(
            "You are a hospital triage assistant. "
            "Patient info:\nGender: {gender}\nAge: {age}\nSymptoms: {symptoms}\n\n"
            "Based on this, suggest the most relevant hospital department "
            "(Neurology, Cardiology, Pulmonology, Gastroenterology, General Medicine, etc). "
            "Return ONLY the department name."
        ),
    )

    prompt = template.format(
        gender=gender,
        age=age,
        symptoms=", ".join(symptoms)
    )

    # Panggil Gemini
    model = genai.GenerativeModel("gemini-flash-latest")
    response = model.generate_content(prompt)

    return response.text.strip()