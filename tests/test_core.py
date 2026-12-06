import unittest

from todo.core import add_task, format_tasks, mark_done


class AddTaskTests(unittest.TestCase):
    def test_adds_task(self):
        self.assertEqual(add_task([], "milk"), [{"title": "milk", "done": False}])

    def test_rejects_blank(self):
        with self.assertRaises(ValueError):
            add_task([], "   ")


class FormatTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(format_tasks([]), "Nothing here.")

    def test_lists(self):
        out = format_tasks([{"title": "milk", "done": False}])
        self.assertEqual(out, "1. [ ] milk")

class MarkDoneTests(unittest.TestCase):
    def test_marks_task_done(self):
        tasks = [{"title": "milk", "done": False}]
        self.assertTrue(mark_done(tasks, 1)[0]["done"])

    def test_does_not_change_original_list(self):
        tasks = [{"title": "milk", "done": False}]
        mark_done(tasks, 1)
        self.assertFalse(tasks[0]["done"])

    def test_rejects_bad_number(self):
        with self.assertRaises(ValueError):
            mark_done([{"title": "milk", "done": False}], 5)


if __name__ == "__main__":
    unittest.main()

