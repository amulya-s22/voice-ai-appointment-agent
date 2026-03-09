session_memory = {}

def store(session_id, data):

    session_memory[session_id] = data


def get(session_id):

    return session_memory.get(session_id)