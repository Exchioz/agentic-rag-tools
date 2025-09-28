import json
import redis
from typing import List

from config.settings import get_settings

settings = get_settings()

class RedisManager:
    def __init__(
        self,
        session_id: str,
        history_url: str = settings.redis_history_url,
        state_url: str = settings.redis_state_url
    ):
        self.session_id = session_id
        self.redis_history = redis.from_url(history_url, decode_responses=True)
        self.redis_state = redis.from_url(state_url, decode_responses=True)

    def save_history(self, messages: List[dict], max_len=10):
        key = f"history:session:{self.session_id}"
        pipeline = self.redis_history.pipeline()
        pipeline.delete(key)
        for msg in messages:
            pipeline.rpush(key, json.dumps(msg))
        pipeline.ltrim(key, -max_len, -1)
        pipeline.execute()

    def load_history(self) -> List:
        key = f"history:session:{self.session_id}"
        try:
            values = self.redis_history.lrange(key, 0, -1)
            return [json.loads(v) for v in values]
        except Exception as e:
            return []

    def delete_state(self):
        pattern = f"*{self.session_id}*"
        cursor = 0
        keys_to_delete = []
        while True:
            cursor, keys = self.redis_state.scan(cursor, match=pattern, count=100)
            keys_to_delete.extend(keys)
            if cursor == 0:
                break
        if keys_to_delete:
            self.redis_state.delete(*keys_to_delete)
        return True