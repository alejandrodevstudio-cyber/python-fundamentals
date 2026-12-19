"""Unit tests for Data Structures."""
import unittest
from src import data_structures as module


class TestDataStructures(unittest.TestCase):

    def test_01_stack_lifo(self):
        s = module.Stack()
        s.push(1)
        s.push(2)
        self.assertEqual([s.pop(), s.pop()], [2, 1])

    def test_02_stack_empty(self):
        with self.assertRaises(IndexError):
            module.Stack().pop()

    def test_03_stack_reuse(self):
        s = module.Stack()
        s.push(1)
        s.pop()
        s.push(3)
        self.assertEqual(s.pop(), 3)

    def test_04_queue_fifo(self):
        q = module.Queue()
        q.enqueue(1)
        q.enqueue(2)
        self.assertEqual([q.dequeue(), q.dequeue()], [1, 2])

    def test_05_queue_empty(self):
        with self.assertRaises(IndexError):
            module.Queue().dequeue()

    def test_06_queue_reuse(self):
        q = module.Queue()
        q.enqueue(1)
        q.dequeue()
        q.enqueue(3)
        self.assertEqual(q.dequeue(), 3)

    def test_07_linked_empty(self):
        self.assertEqual(module.linked_values(None), [])

    def test_08_linked_single(self):
        self.assertEqual(module.linked_values(module.Node(1)), [1])

    def test_09_linked_chain(self):
        self.assertEqual(module.linked_values(module.Node(1, module.Node(2))), [1,2])

    def test_10_tree_empty(self):
        self.assertEqual(module.inorder(None), [])

    def test_11_tree_single(self):
        self.assertEqual(module.inorder(module.TreeNode(1)), [1])

    def test_12_tree_order(self):
        t = module.TreeNode(2, module.TreeNode(1), module.TreeNode(3))
        self.assertEqual(module.inorder(t), [1,2,3])

    def test_13_bfs_order(self):
        self.assertEqual(module.breadth_first({1:[2,3],2:[4]}, 1), [1,2,3,4])

    def test_14_bfs_cycle(self):
        self.assertEqual(module.breadth_first({1:[2],2:[1]},1), [1,2])

    def test_15_bfs_isolated(self):
        self.assertEqual(module.breadth_first({},1), [1])


if __name__ == "__main__":
    unittest.main()
