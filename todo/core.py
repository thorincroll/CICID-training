"""Core logic for the task list. Kept free of I/O so it is easy to test."""


def add_task(tasks, title):
    """Return a new list with `title` appended. Blank titles are rejected."""
    title = title.strip()
    if not title:
        raise ValueError("title must not be empty")
    return tasks + [{"title": title, "done": False}]


def format_tasks(tasks):
    """Render tasks as text lines like '1. [ ] buy milk'."""
    if not tasks:
        return "No tasks."
    return "\n".join(
        f"{i}. [{'x' if t['done'] else ' '}] {t['title']}"
        for i, t in enumerate(tasks, start=1)
    )
