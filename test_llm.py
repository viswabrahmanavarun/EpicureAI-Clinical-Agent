import os
from langchain_google_genai import ChatGoogleGenerativeAI

try:
    with open(".env") as f:
        for line in f:
            if "=" in line:
                key, val = line.strip().split("=", 1)
                os.environ[key] = val.strip('"')
except Exception:
    pass

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0)
try:
    print("Invoking LLM...")
    res = llm.invoke("Hello")
    print("Success:", res.content)
except Exception as e:
    print("Error:", repr(e))
