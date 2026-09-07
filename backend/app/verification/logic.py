from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any

from app.agents.solver import Solution
from app.datasets.logic import LogicProblem


class VerificationStatus(StrEnum):
    VERIFIED = "verified"
    INCORRECT = "incorrect"
    VERIFICATION_ERROR = "verification_error"


@dataclass(frozen=True)
class VerificationResult:
    status: VerificationStatus
    problem_id: str
    expected_answer: str | None
    normalized_answer: str | None
    metadata: dict[str, Any] = field(default_factory=dict)


class LogicVerifier:
    def verify(self, problem: LogicProblem, solution: Solution) -> VerificationResult:
        if problem.problem_id != solution.problem_id:
            return VerificationResult(
                status=VerificationStatus.VERIFICATION_ERROR,
                problem_id=problem.problem_id,
                expected_answer=problem.expected_answer,
                normalized_answer=None,
                metadata={"reason": "problem_id_mismatch"},
            )

        normalized_answer = solution.final_answer.strip().casefold()
        expected_answer = problem.expected_answer.strip().casefold()
        status = (
            VerificationStatus.VERIFIED
            if normalized_answer == expected_answer
            else VerificationStatus.INCORRECT
        )
        return VerificationResult(
            status=status,
            problem_id=problem.problem_id,
            expected_answer=problem.expected_answer,
            normalized_answer=normalized_answer,
            metadata={"method": "deterministic_exact_match", "domain": problem.domain},
        )