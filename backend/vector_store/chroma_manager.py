import chromadb

class ChromaManger():
    def __init__(self):
        self.client = chromadb.PersistentClient(path=r"C:\Users\Acer\Desktop\learning\AILearning\MPAA\backend\vector_store\chroma_data")
        self.collection = self.client.get_or_create_collection("conversation_memories")
        
    def add_memory(
        self,
        id : str,
        document : str,
        metadata : dict
    ):
        
        # VALIDATION
        
        if not isinstance(id, str):
            raise TypeError("ID Must be a String")
        
        if not id.strip():
            raise ValueError("ID must not be empty.")
        
        if not isinstance(document, str):
            raise TypeError("Document must be a string")
        
        if not document.strip():
            raise ValueError("Document must not be empty")
        
        if not isinstance(metadata, dict):
            raise TypeError("Metadata must be a dictionary")
        
        self.collection.add(
                        ids = [id],
                        documents = [document],
                        metadatas = [metadata]
                    )
        
        return True
    
    def get_memory(
        self,
        id: str
    ):
        if not isinstance(id, str):
            raise TypeError("ID Must be string")
        if not id.strip():
            raise ValueError("ID must exist")
        
        result = self.collection.get(ids = [id])
        
        return result
    
    def update_memory(
        self,
        id: str,
        document: str,
        metadata: dict
    ):
        if not isinstance(id, str):
            raise TypeError("ID Must be a String")
        
        if not id.strip():
            raise ValueError("ID must not be empty.")
        
        if not isinstance(document, str):
            raise TypeError("Document must be a string")
        
        if not document.strip():
            raise ValueError("Document must not be empty")
        
        if not isinstance(metadata, dict):
            raise TypeError("Metadata must be a dictionary")
        
        self.collection.update(
            ids = [id],
            documents = [document],
            metadatas = [metadata]
            )
        
        return True
        
    
    def delete_memory(
        self,
        id: str
    ):
        if not isinstance(id, str):
            raise TypeError("ID Must be a string")
        if not id.strip():
            raise ValueError("ID must no be empty.")
        
        self.collection.delete(ids = [id])
        
        return True