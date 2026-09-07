import re
from dataclasses import dataclass
from time import perf_counter
from typing import Any

from app.datasets.logic import LogicProblem
from app.models.base import ModelAdapter


@dataclass(frozen=True)
class Solution:
    problem_id: str
    model: str
    strategy: str
    final_answer: str
    concise_reasoning_summary: str
    latency_seconds: float
    metadata: dict[str, Any]


class Solver:
    def __init__(self, adapter: ModelAdapter):
        self.adapter = adapter

    def solve(self, problem: LogicProblem, strategy: str = "zero_shot") -> Solution:
        prompt = (
            "Solve this logic problem. Return exactly two labeled lines: "
            "ANSWER: <person> and SUMMARY: <one concise sentence>. "
            "Do not include hidden chain-of-thought or a step-by-step transcript.\n\n"
            f"Problem ID: {problem.problem_id}\nProblem: {problem.prompt}"
        )
        started = perf_counter()
        response = self.adapter.generate(prompt)
        latency_seconds = perf_counter() - started
        final_answer, summary = self._parse_response(response.text)
        model_metadata = self.adapter.get_metadata()
        return Solution(
            problem_id=problem.problem_id,
            model=str(model_metadata.get("model", "unknown")),
            strategy=strategy,
            final_answer=final_answer,
            concise_reasoning_summary=summary,
            latency_seconds=latency_seconds,
            metadata={**model_metadata, **response.metadata},
        )

    @staticmethod
    def _parse_response(text: str) -> tuple[str, str]:
        answer_match = re.search(r"^\s*ANSWER\s*:\s*(.+?)\s*$", text, re.IGNORECASE | re.MULTILINE)
        summary_match = re.search(r"^\s*SUMMARY\s*:\s*(.+?)\s*$", text, re.IGNORECASE | re.MULTILINE)
        answer = answer_match.group(1).strip() if answer_match else text.strip().splitlines()[0]
        summary = summary_match.group(1).strip() if summary_match else "Summary not provided by model."
        return answer, summary