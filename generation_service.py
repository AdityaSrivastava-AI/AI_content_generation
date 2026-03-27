import os
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()


class GenerationService:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found in .env")

        genai.configure(api_key=api_key)

        # 🔥 Use Gemini model
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def generate(self, prompt: str) -> str:
        """
        Send prompt to Gemini and get response
        """
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            print("LLM Error:", e)
            return "Error generating content"