from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4

from app.agents.solver import Solution
from app.verification.logic import VerificationResult


@dataclass(frozen=True)
class ExperimentResult:
    experiment_id: str
    problem_id: str
    model: str
    strategy: str
    solution: Solution
    verification: VerificationResult
    latency_seconds: float
    timestamp: str
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def create_experiment_result(solution: Solution, verification: VerificationResult) -> ExperimentResult:
    return ExperimentResult(
        experiment_id=f"EXP-{uuid4().hex[:10].upper()}",
        problem_id=solution.problem_id,
        model=solution.model,
        strategy=solution.strategy,
        solution=solution,
        verification=verification,
        latency_seconds=solution.latency_seconds,
        timestamp=datetime.now(timezone.utc).isoformat(),
        metadata={"verification_method": verification.metadata.get("method")},
    )