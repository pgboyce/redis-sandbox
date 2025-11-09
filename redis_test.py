import redis
From datetime import datetime

r = redis.Redis(
    host='localhost', port=6379,
    password='REPLACE_WITH_ENV_OR_LOCAL_VALUE',
    decode_responses=True
)

r.set("demo:key", f"Test value written at {datetime.now().isoformat()}")
print("Stored key:", r.get("demo:key"))
