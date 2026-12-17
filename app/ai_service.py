import os
from dotenv import load_dotenv
from google.genai import Client

load_dotenv()  # checkthisout !!!

API_KEY = os.getenv("API_KEY")

client = Client(api_key=API_KEY)

def ask_gemini(question, data_summary):
    try:
        prompt = f"""
        You are a business analyst AI.

        Customer Data Summary:
        {data_summary}

        Question:
        {question}

        Give a short, clear business answer.
        """

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        import traceback
        traceback.print_exc()
        return f"Error: {str(e)}"
    
if __name__ == "__main__":
    import requests
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={API_KEY}"
    res = requests.get(url)
    data = res.json()
    for model in data["models"]:
        print(model["name"])