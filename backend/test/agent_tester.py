
from agents.agent import run_agent, MM

# Create a new conversation
conversation_id = MM.create_conversation()

# First message
print("\n--- First Message ---")
result1 = run_agent(
    "What is a matrix?",
    conversation_id
)
print(result1)

# Second message
print("\n--- Second Message ---")
result2 = run_agent(
    "Give me a simple example.",
    conversation_id
)
print(result2)

# Third message
print("\n--- Third Message ---")
result3 = run_agent(
    "How many rows and columns does it have?",
    conversation_id
)
print(result3)

# Retrieve complete conversation history
print("\n--- Complete Conversation History ---")
history = MM.get_recent_message(conversation_id)

for message in history:
    print(f"{message['role']}: {message['content']}")

# Test status
print("\n--- Test Status ---")
print(
    "SUCCESS"
    if result1["success"] and result2["success"] and result3["success"]
    else "FAILED"
)
