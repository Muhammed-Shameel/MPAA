from models.ollama_client import ask_model, ModelResponse
from memory.memory_manager import MemoryManager
from context.context_manager import ContextManager

MM = MemoryManager()
CM = ContextManager()

SYSTEM_PROMPT = (
    "You are a helpful AI assistant. "
    "Explain concepts clearly and accurately."
)


def run_agent(
    user_input: str,
    conversation_id: str
) -> ModelResponse:

    if not isinstance(user_input, str):
        raise ValueError("Input needs to be a string")

    if not user_input.strip():
        raise ValueError("Input cannot be empty")

    if not isinstance(conversation_id, str):
        raise ValueError("Conversation ID needs to be a string")

    # Store user message
    MM.add_message(
        conversation_id,
        "user",
        user_input,
        "completed"
    )

    # Retrieve recent conversation history
    top_n_messages = MM.get_recent_message(
        conversation_id
    )

    prompt_message = CM.select_recent_messages(
                            top_n_messages,
                            4
                        )
    
    # Send system prompt and conversation history to Ollama
    result = ask_model(
        SYSTEM_PROMPT,
        prompt_message
    )

    # Store assistant response only if successful
    if result["success"]:
        MM.add_message(
            conversation_id,
            "assistant",
            result["content"],
            "completed"
        )

    return result