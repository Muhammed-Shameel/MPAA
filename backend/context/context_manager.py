class ContextManager():
    def select_recent_messages(
        self,
        messages: list,
        limit: int
    ) -> list:
        if not isinstance(limit, int) or isinstance(limit, bool):
            raise TypeError("Limit must be an integer")
        if limit <= 0:
            raise ValueError("Limit has to be Positive")
        if not isinstance(messages, list):
            raise TypeError("Messages must be a list")
        return messages[-limit:]