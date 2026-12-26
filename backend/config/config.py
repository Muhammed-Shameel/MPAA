import os
from dotenv import load_dotenv
load_dotenv()

model_name = os.getenv("MODEL_NAME")

ollama_chat_url = os.getenv("OLLAMA_CHAT_URL")
ollama_embd_url = os.getenv("OLLAMA_EMBD_URL")
ollama_timeout = int(os.getenv("OLLAMA_TIMEOUT"))
