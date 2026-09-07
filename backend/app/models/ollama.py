import json
from dataclasses import dataclass
from typing import Any
from urllib import error, request

from app.config import settings
from app.models.base import ModelResponse


@dataclass
class OllamaAdapter:
    model: str = settings.ollama_model
    base_url: str = settings.ollama_base_url
    timeout_seconds: float = settings.ollama_timeout_seconds

    def generate(self, prompt: str, config: dict[str, Any] | None = None) -> ModelResponse:
        options = dict(config or {})
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        if options:
            payload["options"] = options

        body = json.dumps(payload).encode("utf-8")
        http_request = request.Request(
            f"{self.base_url.rstrip('/')}/api/generate",
            data=body,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with request.urlopen(http_request, timeout=self.timeout_seconds) as response:
                result = json.loads(response.read().decode("utf-8"))
        except error.URLError as exc:
            raise RuntimeError(f"Unable to reach Ollama at {self.base_url}: {exc}") from exc
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            raise RuntimeError("Ollama returned an invalid response") from exc

        text = result.get("response")
        if not isinstance(text, str):
            raise RuntimeError("Ollama response did not contain text")

        metadata = {
            "provider": "ollama",
            "model": result.get("model", self.model),
            "done": result.get("done"),
            "prompt_eval_count": result.get("prompt_eval_count"),
            "eval_count": result.get("eval_count"),
        }
        return ModelResponse(text=text, metadata=metadata)

    def get_metadata(self) -> dict[str, Any]:
        return {"provider": "ollama", "model": self.model, "base_url": self.base_url}