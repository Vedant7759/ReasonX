from dataclasses import dataclass


@dataclass(frozen=True)
class LogicProblem:
    problem_id: str
    prompt: str
    expected_answer: str
    domain: str = "logic"


LOGIC_PROBLEMS = (
    LogicProblem(
        problem_id="LOG-001",
        prompt=(
            "Alice, Bob, and Carol each have a different color: red, blue, or green. "
            "Alice does not have red. Bob has blue. Carol does not have green. "
            "Which person has red?"
        ),
        expected_answer="Carol",
    ),
)


def get_logic_problem(problem_id: str = "LOG-001") -> LogicProblem:
    for problem in LOGIC_PROBLEMS:
        if problem.problem_id == problem_id:
            return problem
    raise KeyError(f"Unknown logic problem: {problem_id}")