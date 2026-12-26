from typing import TypedDict, Literal
import uuid
class Message(TypedDict):
    message_id: str
    conversation_id: str
    role: Literal["user", "assistant"]
    content: str
    status: Literal["pending", "completed", "failed"]


class MemoryManager():
    def __init__(self):
        self.conversations: dict[str, list[Message]] = {}
    
    def create_conversation(self) -> str:  
                  
        conversation_id = str(uuid.uuid4())
        
        self.conversations[conversation_id] = []
        
        return conversation_id
    
    def add_message(
        self,
        conversation_id: str,
        role: Literal["user", "assistant"],
        content: str,
        status: Literal["pending", "completed", "failed"]
    ) -> Message:

        if conversation_id not in self.conversations:
            raise ValueError("Conversation does not exist")
        if role not in ["user", "assistant"]:
            raise ValueError("Role does not exist.")
        if not isinstance (content, str):
            raise TypeError("Content has to be string")
        if not content.strip():
            raise ValueError("Content cannot be empty.")
        if status not in ["pending", "completed", "failed"]:
            raise ValueError("Invalid Status")

        message_id = str(uuid.uuid4())

        message: Message = {
            "message_id": message_id,
            "conversation_id": conversation_id,
            "role": role,
            "content": content,
            "status": status
        }

        self.conversations[conversation_id].append(message)

        return message
    
    def get_recent_message(
        self, 
        conversation_id : str
    ) -> list[Message]:
        if conversation_id not in self.conversations:
            raise KeyError("Conversation does not exist") 
        conversations = self.conversations[conversation_id]  
        return list(conversations)
        