import os
import google.generativeai as genai
try:
    with open(".env") as f:
        for line in f:
            if "=" in line:
                key, val = line.strip().split("=", 1)
                os.environ[key] = val.strip('"')
except Exception:
    pass

genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)
