from app.agents.solver import Solver
from app.datasets.logic import LogicProblem
from app.experiments.result import ExperimentResult, create_experiment_result
from app.models.base import ModelAdapter
from app.verification.logic import LogicVerifier


def run_experiment(
    problem: LogicProblem,
    adapter: ModelAdapter,
    strategy: str = "zero_shot",
) -> ExperimentResult:
    solution = Solver(adapter).solve(problem, strategy=strategy)
    verification = LogicVerifier().verify(problem, solution)
    return create_experiment_result(solution, verification)