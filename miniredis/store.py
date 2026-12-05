class Store:
    def __init__(self):
        self._data = {}

    def set(self, key, value):
        self._data[key] = value

    def get(self, key):
        # return the value for this key
        # if the key doesn't exist, return None
        if key not in self._data:
            return None
        else:
            return self._data[key]