import redis
import json

r = redis.Redis(host="redis", port=6379, db=0)

def get_recent_calls(limit=10):
    data = r.lrange("call_history", 0, limit)

    return [json.loads(x.decode()) for x in data]