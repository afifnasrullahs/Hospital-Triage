# 🏥 Hospital Triage System (Gemini-powered)

FastAPI service that recommends the most relevant hospital department using **Gemini**.

---

## 🚀 How to Run

1. **Clone repository:**
   ```bash
   git clone https://github.com/yourname/hospital-triage.git
   cd hospital-triage
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the root directory:
   ```env
   GEMINI_API_KEY=your_real_api_key_here
   ```

4. **Run the server:**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Test the endpoint:**
   ```bash
   curl -X POST http://127.0.0.1:8000/recommend \
     -H "Content-Type: application/json" \
     -d '{"gender": "female", "age": 62, "symptoms": ["pusing", "mual", "sulit berjalan"]}'
   ```

6. **Expected response:**
   ```json
   {
     "recommended_department": "Neurology"
   }
   ```

## 📋 API Endpoints

- `POST /recommend` - Get hospital department recommendation based on patient symptoms

## 🛠️ Requirements

- Python 3.11+
- FastAPI
- Google Gemini API key

## 📝 Usage

Send a POST request to `/recommend` with the following JSON structure:

```json
{
  "gender": "male|female",
  "age": 25,
  "symptoms": ["symptom1", "symptom2", "symptom3"]
}
```

The API will return the most appropriate hospital department for the given symptoms.