from fastapi import FastAPI
import requests

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/generate"

@app.get("/")
def home():
    return {"message": "Recipe chatbot running"}

@app.post("/chat")
def chat(user_input: str):
    prompt = f"Suggest a recipe using these ingredients: {user_input}"

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "phi3",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()
    return {"response": result["response"]}