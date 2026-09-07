from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass(frozen=True)
class ModelResponse:
    text: str
    metadata: dict[str, Any] = field(default_factory=dict)


class ModelAdapter(Protocol):
    def generate(self, prompt: str, config: dict[str, Any] | None = None) -> ModelResponse:
        """Generate a response without exposing hidden chain-of-thought."""

    def get_metadata(self) -> dict[str, Any]:
        """Return provider and model metadata."""