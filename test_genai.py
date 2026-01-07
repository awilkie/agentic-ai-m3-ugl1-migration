import os
from dotenv import load_dotenv
load_dotenv()

try:
    from google import genai
    api_key = os.getenv("GOOGLE_API_KEY")
    client = genai.Client(api_key=api_key)
    
    print("Listing models:")
    for m in client.models.list(config={'page_size': 10}):
        print(m.name)
        
except Exception as e:
    print(f"Error: {e}")
