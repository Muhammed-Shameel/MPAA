
from vector_store.chroma_manager import ChromaManger
import sys

manager = ChromaManger()

memory_id = "persistence_test_001"

if len(sys.argv) != 2:
    raise ValueError("Use: save or load")

mode = sys.argv[1]

if mode == "save":

    manager.delete_memory(memory_id)

    manager.add_memory(
        memory_id,
        "ChromaDB can persist data locally across application restarts.",
        {
            "category": "testing",
            "purpose": "persistence"
        }
    )

    print("Memory saved successfully.")

elif mode == "load":

    result = manager.get_memory(memory_id)

    assert memory_id in result["ids"], "Memory was not found!"

    assert result["documents"][0] == (
        "ChromaDB can persist data locally across application restarts."
    )

    assert result["metadatas"][0]["purpose"] == "persistence"

    print("PASSED: Memory survived application restart.")
    print(result)

else:
    raise ValueError("Invalid mode. Use save or load.")
