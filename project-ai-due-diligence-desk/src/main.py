"""AI Due Diligence Desk prototype scaffolding."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass
class ProjectConfig:
    """Runtime configuration for AI Due Diligence Desk."""

    model: str = "gpt-4o-mini"
    enable_reflexion: bool = True
    notes: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


class AIDueDiligenceDesk:
    """Produces repeatable diligence briefs with citations."""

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
    copilot = AIDueDiligenceDesk()
    print(
        "Stub for AI Due Diligence Desk initialized. Replace run_demo/plan_graph with real logic."
    )
