from dataclasses import dataclass, field
from typing import List


@dataclass
class Task:
    id: str
    title: str
    goal: str
    context: str = ""
    constraints: List[str] = field(default_factory=list)
    acceptance: List[str] = field(default_factory=list)
    verification: str = ""
    depends_on: List[str] = field(default_factory=list)
    files: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"id": self.id, "title": self.title, "goal": self.goal,
                "context": self.context, "constraints": self.constraints,
                "acceptance": self.acceptance, "verification": self.verification,
                "depends_on": self.depends_on, "files": self.files}


@dataclass
class Plan:
    requirement: str
    tasks: List[Task] = field(default_factory=list)
    batches: List[List[str]] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"requirement": self.requirement,
                "tasks": [t.to_dict() for t in self.tasks],
                "batches": self.batches}
