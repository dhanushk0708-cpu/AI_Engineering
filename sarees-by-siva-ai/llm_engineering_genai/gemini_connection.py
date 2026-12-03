import os
from dotenv import load_dotenv
from google import genai 

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("key missing")

client = genai.Client(api_key=api_key)
print("gemini initialied")



response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents= "explain gen ai in simple english with one example in 4 lines"

)

print(response.text)
print("\n Token usage")
print(response.usage_metadata)


client.close()