
from vector_store.chroma_manager import ChromaManger


def test_chroma_crud():
    manager = ChromaManger()

    memory_id = "crud_test_001"

    print("\n--- Test 1: Add Memory ---")

    manager.add_memory(
        memory_id,
        "Python is a programming language.",
        {"category": "programming"}
    )

    result = manager.get_memory(memory_id)

    assert memory_id in result["ids"]
    assert result["documents"][0] == "Python is a programming language."
    assert result["metadatas"][0]["category"] == "programming"

    print("PASSED: Memory added successfully")

    print("\n--- Test 2: Update Memory ---")

    manager.update_memory(
        memory_id,
        "Python is widely used in AI and machine learning.",
        {"category": "AI"}
    )

    result = manager.get_memory(memory_id)

    assert result["documents"][0] == "Python is widely used in AI and machine learning."
    assert result["metadatas"][0]["category"] == "AI"

    print("PASSED: Memory updated successfully")

    print("\n--- Test 3: Delete Memory ---")

    manager.delete_memory(memory_id)

    result = manager.get_memory(memory_id)

    assert result["ids"] == []
    print("PASSED: Memory deleted successfully")

    print("\n--- Test 4: Update Nonexistent Memory ---")

    manager.update_memory(
        "nonexistent_001",
        "This memory does not exist.",
        {"category": "test"}
    )

    result = manager.get_memory("nonexistent_001")

    assert result["ids"] == []
    print("PASSED: Nonexistent memory was not created")

    print("\n--- ALL TESTS PASSED ---")


if __name__ == "__main__":
    test_chroma_crud()
