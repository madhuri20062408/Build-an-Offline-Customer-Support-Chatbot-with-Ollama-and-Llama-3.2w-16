import requests
try:
    response = requests.get("http://localhost:11434/api/tags")
    print(response.json())
except Exception as e:
    print(f"Error connecting to Ollama: {e}")
