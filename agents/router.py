import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")  # Your current model

def detect_intent(query: str) -> str:
    """
    Classify user query into one of the intents
    """
    prompt = f"""
Classify the intent of the user query into one of:
- return
- refund
- exchange
- shipping
- cancellation
- damaged
- contact
- order_tracking
- product_availability
- complaint

Query: {query}
Return only the intent name.
"""
    response = model.generate_content(prompt)
    return response.text.strip().lower()