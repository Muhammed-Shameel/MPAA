import urllib.error as error
import urllib.request as request
import json
from config.config import model_name, ollama_chat_url, ollama_timeout
from config.logging_config import setup_config, get_logger
from typing import TypedDict

if not model_name:
    raise ValueError("Model Cannot be Imported")

setup_config()
logger = get_logger(__name__)

class ModelResponse(TypedDict):
    success : bool
    content : str | None
    error   : str | None
    
# Function to ask the ollama model
def ask_model(system_prompt ,messages: list) -> ModelResponse:
    
    if not isinstance(messages, list):
        raise ValueError("Messages must be a list")
    if messages == []:
        raise ValueError("messages cannot be empty")
    for message in messages:
        if not isinstance(message, dict):
            raise TypeError("Every Value in the list must be a Directory")
        if not "role" in message or not  "content" in message:
            raise KeyError("Both role and content should exist in the Dict")
        if not isinstance(message["role"],str) or not isinstance(message["content"],str):
            raise TypeError("Both role and content must be str")
    system_message = [
        {"role" : "system", "content" : system_prompt}
    ]
    
    mm_messages = [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in messages
    ]
    
    ollama_messages = system_message + mm_messages
    
    content = {
        "model": model_name, #model name
        "messages":ollama_messages,
        "stream": False
               }
    try:
        logger.info("Sending Request to Ollama")
        req = request.Request(
            ollama_chat_url, # ollama api
            data=json.dumps(content).encode("utf-8"), # into bytes
            headers={"Content-Type": "application/json"} # receive as json
            )
        with request.urlopen(req, timeout = ollama_timeout) as response:
            status_code = response.status #Status code like 200, 400 and so on.
            data = response.read() # reads the data
            response_text = data.decode("utf-8") # decode back
            result = json.loads(response_text) # convert back json to dict
            if not isinstance(result, dict): # checking if its not dict or not
                raise ValueError("Ollama Response must be a Dictionary")
            message = result.get("message")
            if not isinstance(message, dict):
                raise ValueError("Ollama Response has an invalide message")
            res_content = message.get("content")
            if not isinstance(res_content, str):
                raise ValueError("Ollama response has invalid content")
            logger.info("Succesfully Received Response from Ollama | HTTP Status: %s", status_code)
        return {
            "success" : True,
            "content" : res_content,
            "error"   : None
        }
    # ERRORS 
    except KeyError as e:
        logger.error("Missing key in Ollama response: %s", e)
        return {
            "success": False,
            "content": None,
            "error": f"Missing key in Ollama response: {e}"
        }
    except error.HTTPError as e:
        logger.error("HTTP error | Status: %s | Reason: %s", e.code, e.reason) # error for HTTP issues
        return {
            "success" : False,
            "content" : None,
            "error"   : f"HTTP error: {e.code} - {e.reason}"
        }
    except error.URLError as e: 
        logger.error("URL error: %s", e.reason) # error for url issues
        return {
            "success" : False,
            "content" : None,
            "error"   : f"Couldn't connect to Ollama"
        }
    except TimeoutError:
        logger.error("Request timed out")
        return {
            "success" : False,
            "content" : None,
            "error"   : f"Request timed out"
        }
    except json.JSONDecodeError:
        logger.error("Invalid JSON Response") # error for invalid json
        return {
            "success" : False,
            "content" : None,
            "error"   : f"Invalid JSON response."
        }
    except ValueError as e:
        logger.error("Invalid Ollama response structure: %s", e)
        return {
            "success": False,
            "content": None,
            "error": str(e)
        }        
        
system_prompt = "You are a mathematician, explain concept in simple terms in 250 characters."

print(ask_model(system_prompt,[
    {"role": "user", "content": "Explain eigenvalues"}
]))
        