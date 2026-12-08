class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.right = Node(0, 0)
        self.left = Node(0, 0)

        self.right.prev = self.left
        self.left.next = self.right

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.val
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.remove(node)
            self.insert(node)
        else:
            new_node = Node(key, value)          
            self.cache[key] = new_node
            self.insert(new_node)
            if len(self.cache) > self.cap:
                lru = self.left.next
                self.remove(lru)
                lru_key = lru.key
                del self.cache[lru_key]
                
    def insert(self, node):
        node.next = self.right
        node.prev = self.right.prev
        self.right.prev.next = node
        self.right.prev = node
        
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        
class Node:
    def __init__(self, key, val):
        self.val = val
        self.key = key

        self.next = None
        self.prev = None

