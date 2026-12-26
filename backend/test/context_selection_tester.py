"""
from memory.memory_manager import MemoryManager
from context.context_manager import ContextManager

MM = MemoryManager()
CM = ContextManager()

# Create conversation
conversation_id = MM.create_conversation()

# Add 8 messages
messages = [
    ("user", "Hello"),
    ("assistant", "Hi!"),
    ("user", "What is Python?"),
    ("assistant", "Python is a programming language."),
    ("user", "What is a variable?"),
    ("assistant", "A variable stores a value."),
    ("user", "What is a function?"),
    ("assistant", "A function is reusable code."),
]

for role, content in messages:
    MM.add_message(
        conversation_id,
        role,
        content,
        "completed"
    )

# Retrieve complete history
history = MM.get_recent_message(conversation_id)

# Select latest 4 messages
selected = CM.select_recent_messages(history, 4)

# Test 1: Complete history
print("\n--- Test 1: Memory ---")
print("Expected: 8")
print("Actual:", len(history))

# Test 2: Context limit
print("\n--- Test 2: Context Size ---")
print("Expected: 4")
print("Actual:", len(selected))

# Test 3: Correct selection and order
print("\n--- Test 3: Selected Messages ---")
for message in selected:
    print(f"{message['role']}: {message['content']}")

expected = messages[-4:]
actual = [
    (message["role"], message["content"])
    for message in selected
]

print("\n--- Final Result ---")
print("Memory:", len(history) == 8)
print("Context:", len(selected) == 4)
print("Order:", actual == expected)

"""


from vector_store.chroma_manager import ChromaManger


def test_get_memory():
    manager = ChromaManger()

    print("--- ChromaDB Get Memory Tests ---")

    # Test 1: Add and retrieve an existing memory
    memory_id = "test_memory_001"

    manager.collection.upsert(
        ids=[memory_id],
        documents=["Python is a programming language."],
        metadatas=[{"category": "programming"}]
    )

    result = manager.get_memory(memory_id)

    print("\nTest 1: Existing ID")
    print(result)

    assert memory_id in result["ids"]
    assert result["documents"][0] == "Python is a programming language."

    # Test 2: Nonexistent ID
    result = manager.get_memory("does_not_exist")

    print("\nTest 2: Nonexistent ID")
    print(result)

    assert result["ids"] == []

    # Test 3: Empty ID
    print("\nTest 3: Empty ID")

    try:
        manager.get_memory("")
        assert False, "Expected ValueError"
    except ValueError:
        print("PASSED: ValueError raised")

    # Test 4: Integer ID
    print("\nTest 4: Integer ID")

    try:
        manager.get_memory(123)
        assert False, "Expected TypeError"
    except TypeError:
        print("PASSED: TypeError raised")

    print("\nAll tests passed!")


if __name__ == "__main__":
    test_get_memory()
