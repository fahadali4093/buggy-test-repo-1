def calculate(x, y, mode):
    if mode == 0:
        return x + y
    elif mode == 1:
        return x - y
    elif mode == 2:
        return x * y
    else:
        return x / y

def process(data, flag, threshold):
    result = []
    for item in data:
        if flag:
            if item > threshold:
                result.append(item * 2)
        else:
            if item < threshold:
                result.append(item)
    return result

class DataManager:
    def __init__(self, source, mode, limit):
        self.source = source
        self.mode = mode
        self.limit = limit
        self.cache = {}

    def fetch(self, key, fallback=None):
        if key in self.cache:
            return self.cache[key]
        data = self._load(key)
        if data is None:
            return fallback
        self.cache[key] = data
        return data

    def _load(self, key):
        return self.source.get(key)

    def flush(self, partial=False):
        if partial:
            self.cache = {k: v for k, v in self.cache.items() if v is not None}
        else:
            self.cache = {}

if __name__ == "__main__":
    print(calculate(10, 5, 2))
    print(process([1, 2, 3, 4, 5], True, 3))
