from typing import Any

from app.datasets.logic import get_logic_problem
from app.models.base import ModelResponse
from app.pipeline import run_experiment


class MockAdapter:
    def generate(self, prompt: str, config: dict[str, Any] | None = None) -> ModelResponse:
        assert "LOG-001" in prompt
        return ModelResponse("ANSWER: Carol\nSUMMARY: Bob has blue, so Carol has red.")

    def get_metadata(self) -> dict[str, Any]:
        return {"provider": "mock", "model": "mock-model"}


def test_pipeline_creates_verified_result_without_ollama() -> None:
    result = run_experiment(get_logic_problem(), MockAdapter())
    assert result.experiment_id.startswith("EXP-")
    assert result.verification.status == "verified"
    assert result.solution.final_answer == "Carol"
    assert result.to_dict()["problem_id"] == "LOG-001"