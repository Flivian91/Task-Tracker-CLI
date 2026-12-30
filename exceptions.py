class TaskError(Exception):
    """Base exception for all Task Tracker domain errors."""
    pass


class TaskNotFoundError(TaskError):
    """Raised when a requested task ID does not exist."""
    pass


class InvalidTaskInputError(TaskError):
    """Raised when a task description or status is invalid."""
    pass


class StorageError(TaskError):
    """Raised when reading from or writing to tasks.json fails (e.g., corrupted JSON)."""
    pass
