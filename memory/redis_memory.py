import redis

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

def save_session(session_id, data):
    r.set(session_id, str(data))

def get_session(session_id):
    return r.get(session_id) 
