import datetime


class Task:
    available_status = frozenset(["todo", "in_progress", "done"])

    def __init__(
        self,
        id: int,
        description: str,
        status: str = "todo",
        createdAt: str | None = None,
        updatedAt: str | None = None,
    ):
        if type(id) is not int:
            raise TypeError("Task ID must be an integer.")
        
        if status not in self.available_status:
            raise ValueError(f"Invalid task status: '{status}'.")

        now = datetime.datetime.now().strftime("%c")
        self.__id = id
        self.description = description
        self.__status = status
        self.__createdAt = createdAt if createdAt is not None else now
        self.__updatedAt = updatedAt if updatedAt is not None else now

    @property
    def task_id(self):
        return self.__id

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if not isinstance(value, str):
            raise TypeError("Task description must be a string.")

        normalized_description = value.strip()
        if not normalized_description:
            raise ValueError("Task description cannot be empty.")

        self.__description = normalized_description
        self.updatedAt = datetime.datetime.now().strftime("%c")

    @property
    def status(self):
        return self.__status

    @property
    def createdAt(self):
        return self.__createdAt

    @property
    def updatedAt(self):
        return self.__updatedAt

    @updatedAt.setter
    def updatedAt(self, value):
        self.__updatedAt = value

    def mark_task_in_progress(self):
        if self.__status != "todo":
            raise ValueError("Task status must be 'todo' to mark as in progress.")

        self.__status = "in_progress"
        self.updatedAt = datetime.datetime.now().strftime("%c")

    def mark_task_done(self):
        if self.__status != "in_progress":
            raise ValueError("Task status must be 'in_progress' to mark as done.")

        self.__status = "done"
        self.updatedAt = datetime.datetime.now().strftime("%c")

    def to_dict(self):
        return {
            "id": self.__id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            description=data["description"],
            status=data.get("status", "todo"),
            createdAt=data.get("createdAt"),
            updatedAt=data.get("updatedAt"),
        )
