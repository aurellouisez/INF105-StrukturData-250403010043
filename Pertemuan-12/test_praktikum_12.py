import unittest
from praktikum_12 import MinHeap, MaxHeap, TaskPriorityQueue, heap_sort_ascending
class TestHeapAndPriorityQueue(unittest.TestCase):
    def test_min_heap_operations(self):
        h = MinHeap()
        for val in [40, 20, 60, 10, 50]:
            h.insert(val)
        self.assertEqual(h.peek(), 10)
        self.assertEqual(h.extract_min(), 10)
        self.assertEqual(h.extract_min(), 20)
        self.assertEqual(len(h), 3)
    def test_max_heap_operations(self):
        h = MaxHeap()
        for val in [90, 80, 70, 30, 10, 60, 50]:
            h.insert(val)
        h.insert(95)
        self.assertEqual(h.extract_max(), 95)
        self.assertEqual(h.extract_max(), 90)
    def test_heap_sort_ascending(self):
        raw = [38, 27, 43, 3, 9, 82, 10]
        self.assertEqual(heap_sort_ascending(raw), sorted(raw))
    def test_priority_queue_tie_breaker(self):
        pq = TaskPriorityQueue()
        pq.insert_task(3, "Compile")
        pq.insert_task(1, "Interrupt Keyboard")
        pq.insert_task(1, "Memory Fault")
        pq.insert_task(2, "Render UI")
        self.assertEqual(pq.get_highest_priority_task(), (1, "Interrupt Keyboard"))
        self.assertEqual(pq.get_highest_priority_task(), (1, "Memory Fault"))
        self.assertEqual(pq.get_highest_priority_task(), (2, "Render UI"))
        self.assertEqual(pq.get_highest_priority_task(), (3, "Compile"))
    def test_peek_next_patient(self):
        pq = TaskPriorityQueue()
        pq.insert_task(3, "Andi")
        pq.insert_task(1, "Citra")
        pq.insert_task(1, "Fajar")

        self.assertEqual(
            pq.peek_next_patient(),
            (1, "Citra")
        )

        self.assertEqual(
            pq.get_highest_priority_task(),
            (1, "Citra")
        )
if __name__ == '__main__':
    unittest.main()