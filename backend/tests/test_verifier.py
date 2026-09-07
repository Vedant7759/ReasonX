from app.agents.solver import Solution
from app.datasets.logic import get_logic_problem
from app.verification.logic import LogicVerifier, VerificationStatus


def make_solution(answer: str, problem_id: str = "LOG-001") -> Solution:
    return Solution(problem_id, "test-model", "zero_shot", answer, "summary", 0.01, {})


def test_logic_verifier_accepts_correct_answer() -> None:
    result = LogicVerifier().verify(get_logic_problem(), make_solution("Carol"))
    assert result.status == VerificationStatus.VERIFIED


def test_logic_verifier_rejects_incorrect_answer() -> None:
    result = LogicVerifier().verify(get_logic_problem(), make_solution("Alice"))
    assert result.status == VerificationStatus.INCORRECT


def test_logic_verifier_reports_problem_mismatch() -> None:
    result = LogicVerifier().verify(get_logic_problem(), make_solution("Carol", "LOG-999"))
    assert result.status == VerificationStatus.VERIFICATION_ERROR