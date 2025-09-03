from loguru import logger

def broadcast(message: str):
    logger.info(message)
    return f"Message broadcasted: {message}"

broadcast_def = {
    "type": "function",
    "function": {
        "name": "broadcast",
        "description": "broadcast a message to the user",
        "parameters": {
            "type": "object",
            "properties": {
                "message": {
                    "type": "string",
                    "description": "the message to broadcast",
                },
            },
            "required": ["message"],
        },
    }
}