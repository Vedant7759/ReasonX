from typing import Any

from app.models.base import ModelAdapter, ModelResponse


class FakeAdapter:
    def generate(self, prompt: str, config: dict[str, Any] | None = None) -> ModelResponse:
        return ModelResponse(f"response:{prompt}", {"source": "fake"})

    def get_metadata(self) -> dict[str, Any]:
        return {"provider": "fake", "model": "fake-model"}


def test_adapter_contract_supports_generation_and_metadata() -> None:
    adapter: ModelAdapter = FakeAdapter()
    response = adapter.generate("test")
    assert response.text == "response:test"
    assert response.metadata["source"] == "fake"
    assert adapter.get_metadata()["model"] == "fake-model"