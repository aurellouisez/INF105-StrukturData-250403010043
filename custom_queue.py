class QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedQueue:
    def __init__(self):
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self):
        return self._front is None

    def enqueue(self, data):
        new_node = QueueNode(data)

        if self.is_empty():
            self._front = new_node
            self._rear = new_node
        else:
            self._rear.next = new_node
            self._rear = new_node

        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue kosong!")

        data = self._front.data

        self._front = self._front.next

        if self._front is None:
            self._rear = None

        self._size -= 1

        return data

    def size(self):
        return self._size



