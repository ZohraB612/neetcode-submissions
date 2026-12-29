class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None 

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.oldest = Node(0,0)
        self.newest = Node(0,0)
        self.oldest.next = self.newest
        self.newest.prev = self.oldest

    def remove(self, node):
        before = node.prev
        after = node.next
        before.next = after
        after.prev = before

    def add(self, node):
        before = self.newest.prev
        before.next = node
        node.prev = before
        node.next = self.newest
        self.newest.prev = node

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self.remove(node)
        self.add(node)

        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        node = Node(key, value)
        self.cache[key] = node
        self.add(node)
        if len(self.cache) > self.capacity:
            old = self.oldest.next
            self.remove(old)
            del self.cache[old.key]

        
