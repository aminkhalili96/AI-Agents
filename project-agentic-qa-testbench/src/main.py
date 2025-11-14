"""Agentic QA Testbench prototype scaffolding."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal


@dataclass
class ProjectConfig:
    """Runtime configuration for Agentic QA Testbench."""

    model: str = "gpt-4o-mini"
    enable_reflexion: bool = True
    notes: str | None = None
    extra: dict[str, Any] = field(default_factory=dict)


class AgenticQATestbench:
    """Runs automated reliability checks across agent prompts and tools."""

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
    copilot = AgenticQATestbench()
    print(
        "Stub for Agentic QA Testbench initialized. Replace run_demo/plan_graph with real logic."
    )
