"""Learning Companion Platform prototype scaffolding."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass
class ProjectConfig:
    """Runtime configuration for Learning Companion Platform."""

    model: str = "gpt-4o-mini"
    enable_reflexion: bool = True
    notes: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


class LearningCompanionPlatform:
    """Guides learners through uploaded material with adaptive tutoring."""

    def __init__(self, config: ProjectConfig | None = None) -> None:
        self.config = config or ProjectConfig()

    def plan_graph(self) -> None:
        """Describe or build the LangGraph graph for this project."""

        raise NotImplementedError("Wire LangGraph nodes, tools, and state here.")

    def run_demo(self, *, mode: Literal["cli", "api"] = "cli") -> None:
        """Placeholder execution entrypoint."""

        raise NotImplementedError(
            "Implement the orchestration logic that the README outlines."
        )


if __name__ == "__main__":
    copilot = LearningCompanionPlatform()
    print(
        "Stub for Learning Companion Platform initialized. Replace run_demo/plan_graph with real logic."
    )
