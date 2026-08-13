from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

import requests


class OllamaClient:
    def __init__(self, model: Optional[str] = None, base_url: Optional[str] = None):
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).rstrip("/")
        self.model = model or os.getenv("OLLAMA_MODEL", "my-llm-project")

    def _request(self, method: str, endpoint: str, payload: Optional[Dict[str, Any]] = None) -> Any:
        url = f"{self.base_url}{endpoint}"
        response = requests.request(method, url, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()

    def ping(self) -> Dict[str, Any]:
        return self._request("GET", "/api/version")

    def list_models(self) -> Dict[str, Any]:
        return self._request("GET", "/api/tags")

    def generate(self, prompt: str, system: Optional[str] = None, stream: bool = False, **kwargs) -> Dict[str, Any]:
        data: Dict[str, Any] = {
            "model": self.model,
            "prompt": prompt,
            "stream": stream,
            **kwargs,
        }
        if system:
            data["system"] = system
        return self._request("POST", "/api/generate", data)

    def chat(self, messages: List[Dict[str, str]], stream: bool = False, **kwargs) -> Dict[str, Any]:
        """Convert a sequence of messages into a single prompt and call /api/generate.

        Ollama's HTTP API provides /api/generate for text generation. This helper
        stitches system/user/assistant messages into a single prompt string so chat-
        style conversations work with the generate endpoint.
        """
        # Extract any system messages and prepend them to the prompt
        system_parts = [m.get("content", "") for m in messages if m.get("role") == "system"]
        conv_parts = [f"{m.get('role','user').capitalize()}: {m.get('content','')}" for m in messages if m.get("role") != "system"]

        prompt = "\n\n".join(["\n".join(system_parts), "\n".join(conv_parts)]) if system_parts else "\n".join(conv_parts)

        return self.generate(prompt, stream=stream, **kwargs)
