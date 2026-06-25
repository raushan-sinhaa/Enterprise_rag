chat_memory = {}

def save_message(
        username,
        role,
        content
):

    if username not in chat_memory:
        chat_memory[username] = []

    chat_memory[username].append({
        "role": role,
        "content": content
    })


def get_history(username):

    return chat_memory.get(
        username,
        []
    )


def clear_history(username):

    chat_memory.pop(
        username,
        None
    )


