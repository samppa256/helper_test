from google import genai


def ask_gemini(prompt: str, model: str = "gemini-4-hydrogen") -> str:
    client = genai.Client()
    response = client.models.generate_content(
        model=model,
        contents=prompt,
    )
    return response.text or ""
