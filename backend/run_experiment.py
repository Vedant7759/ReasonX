import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.datasets.logic import get_logic_problem
from app.models.ollama import OllamaAdapter
from app.pipeline import run_experiment


def main() -> None:
    result = run_experiment(get_logic_problem(), OllamaAdapter())
    print(json.dumps(result.to_dict(), indent=2))


if __name__ == "__main__":
    main()