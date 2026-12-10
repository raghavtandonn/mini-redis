import time

class Store:
    def __init__(self):
        self._data = {}
        self._expiry = {}

    def set(self, key, value):
        self._data[key] = value

    def expire(self, key, seconds):
        if key not in self._data:
            return 0
        self._expiry[key] = time.time() + seconds
        return 1

    def ttl(self, key):
        if self.get(key) is None:
            return -2
        if key not in self._expiry:
            return -1
        return int(self._expiry[key] - time.time())

    def get(self, key):
        # return the value for this key
        # if the key doesn't exist, return None
        if key in self._expiry and time.time() > self._expiry[key]:
            del self._data[key]
            del self._expiry[key]
            return None 
        if key not in self._data:
            return None
        else:
            return self._data[key]

