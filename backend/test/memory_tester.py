
from models.ollama_client import ask_model
from memory.memory_manager import MemoryManager

MM = MemoryManager()

# Create a conversation
conversation_id = MM.create_conversation()

# Add a message with all five fields
MM.add_message(
    conversation_id,
    "user",
    "Explain eigenvalues in simple terms.",
    "completed"
)

# Retrieve conversation history
messages = MM.get_recent_message(conversation_id, 3)

# System prompt
system_prompt = (
    "You are a mathematician. "
    "Explain concepts simply and accurately."
)

# Test Ollama client
result = ask_model(system_prompt, messages)

# Display results
print("\n--- Ollama Response ---")
print(result)

print("\n--- Original MemoryManager Messages ---")
print(messages)

print("\n--- Test Status ---")
print("SUCCESS" if result["success"] else "FAILED")
