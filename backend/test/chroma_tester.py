
from vector_store.chroma_manager import ChromaManger


def test_chroma_connection():
    print("--- ChromaDB Connection Test ---")

    # Create first instance
    manager1 = ChromaManger()

    print("First manager initialized.")
    print("Collection:", manager1.collection.name)

    # Create second instance
    manager2 = ChromaManger()

    print("Second manager initialized.")
    print("Collection:", manager2.collection.name)

    # Verify collection names
    assert manager1.collection.name == "conversation_memories"
    assert manager2.collection.name == "conversation_memories"

    print("\n--- Test Results ---")
    print("Connection: PASSED")
    print("Collection creation/retrieval: PASSED")


if __name__ == "__main__":
    test_chroma_connection()
