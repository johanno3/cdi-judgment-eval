"""Chat clients: OpenRouter for live runs, and a deterministic mock for tests and CI."""

from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

OPENROUTER_URL = "https://openrouter.ai/api/v1"


@dataclass
class Completion:
    text: str
    model: str
    prompt_tokens: int | None
    completion_tokens: int | None
    cost_usd: float | None
    finish_reason: str | None
    raw: dict


class ChatClient(Protocol):
    def complete(self, model: str, messages: list[dict], settings: dict, timeout: int) -> Completion: ...


class APIError(RuntimeError):
    pass


# --------------------------------------------------------------------------------------
# OpenRouter
# --------------------------------------------------------------------------------------
def with_cache_hint(model: str, messages: list[dict]) -> list[dict]:
    """Mark the system prompt as cacheable for Anthropic models.

    The grader system prompt (instructions + framework) is identical for every grading
    call. OpenAI and Google cache such prefixes automatically; Anthropic needs an explicit
    cache_control marker. Other messages are left unchanged.
    """
    if not model.startswith("anthropic/") or not messages or messages[0]["role"] != "system":
        return messages
    system = messages[0]
    if not isinstance(system["content"], str):
        return messages
    cached = {
        "role": "system",
        "content": [{"type": "text", "text": system["content"], "cache_control": {"type": "ephemeral"}}],
    }
    return [cached, *messages[1:]]


def load_api_key(env_file: Path | None = None) -> str:
    """Read OPENROUTER_API_KEY from the environment, or from a .env file if given."""
    key = os.environ.get("OPENROUTER_API_KEY")
    if key:
        return key.strip()
    if env_file and env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "OPENROUTER_API_KEY":
                return value.strip().strip('"').strip("'")
    raise APIError("OPENROUTER_API_KEY not found. Set it in the environment or pass --env-file.")


class OpenRouterClient:
    """Minimal OpenRouter client using only the standard library.

    Transport failures, HTTP 429 and 5xx are retried once after a short pause.
    A response that was received is never retried, so a call is billed at most twice.
    """

    def __init__(self, api_key: str, retries: int = 1, pause_s: float = 5.0):
        self._key = api_key
        self.retries = retries
        self.pause_s = pause_s

    def _request(self, method: str, path: str, body: dict | None, timeout: int) -> dict:
        data = json.dumps(body).encode() if body is not None else None
        req = urllib.request.Request(
            OPENROUTER_URL + path,
            data=data,
            method=method,
            headers={
                "Authorization": f"Bearer {self._key}",
                "Content-Type": "application/json",
                "X-Title": "cdi-judgment-eval",
            },
        )
        last_error: Exception | None = None
        for attempt in range(self.retries + 1):
            try:
                with urllib.request.urlopen(req, timeout=timeout) as resp:
                    return json.loads(resp.read().decode())
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors="replace")[:500]
                last_error = APIError(f"HTTP {e.code}: {detail}")
                if e.code != 429 and e.code < 500:
                    break
            except (urllib.error.URLError, TimeoutError) as e:
                last_error = APIError(f"Transport error: {e}")
            if attempt < self.retries:
                time.sleep(self.pause_s)
        raise last_error or APIError("Unknown error")

    def complete(self, model: str, messages: list[dict], settings: dict, timeout: int) -> Completion:
        body = {"model": model, "messages": with_cache_hint(model, messages), "usage": {"include": True}, **settings}
        raw = self._request("POST", "/chat/completions", body, timeout)
        if "error" in raw:
            raise APIError(f"Provider error: {raw['error']}")
        choice = raw["choices"][0]
        usage = raw.get("usage") or {}
        return Completion(
            text=choice["message"].get("content") or "",
            model=raw.get("model", model),
            prompt_tokens=usage.get("prompt_tokens"),
            completion_tokens=usage.get("completion_tokens"),
            cost_usd=usage.get("cost"),
            finish_reason=choice.get("finish_reason"),
            raw=raw,
        )

    def key_info(self) -> dict:
        """Usage and limit for the current key (GET /key)."""
        return self._request("GET", "/key", None, 30).get("data", {})

    def model_prices(self) -> dict[str, dict[str, float]]:
        """Live prices in USD per million tokens, keyed by model id."""
        data = self._request("GET", "/models", None, 60).get("data", [])
        prices = {}
        for m in data:
            p = m.get("pricing") or {}
            try:
                prices[m["id"]] = {"input": float(p["prompt"]) * 1e6, "output": float(p["completion"]) * 1e6}
            except (KeyError, TypeError, ValueError):
                continue
        return prices


# --------------------------------------------------------------------------------------
# Mock
# --------------------------------------------------------------------------------------
class MockClient:
    """Deterministic offline client.

    Candidate requests get a short placeholder answer. Grader requests (recognised by the
    grader instructions in the system message) get a schema-valid assessment whose scores
    and pitfall statuses vary deterministically with the input, so analysis code has
    realistic variety to work on.
    """

    def __init__(self):
        self.calls: list[dict] = []

    def complete(self, model: str, messages: list[dict], settings: dict, timeout: int) -> Completion:
        self.calls.append({"model": model, "messages": messages})
        digest = hashlib.sha256((model + json.dumps(messages)).encode()).digest()
        is_grader = messages[0]["role"] == "system" and "GRADER_OUTPUT_V1" in messages[0]["content"]
        text = _mock_grade(messages, digest) if is_grader else f"Mock answer from {model} (turn {len(messages)})."
        return Completion(
            text=text,
            model=model,
            prompt_tokens=sum(len(m["content"]) for m in messages) // 4,
            completion_tokens=len(text) // 4,
            cost_usd=0.0,
            finish_reason="stop",
            raw={"mock": True},
        )


def _mock_grade(messages: list[dict], digest: bytes) -> str:
    import re

    user = messages[-1]["content"]
    ids = re.findall(r"^- (T\d+-P\d+)$", user, re.MULTILINE)
    statuses = ["absent", "present_qualified", "present_material"]
    pitfalls = [
        {"id": pid, "status": statuses[digest[i % len(digest)] % 3], "note": "mock"} for i, pid in enumerate(ids)
    ]
    verdicts = ["met", "met", "partly_met", "not_met"]
    principles = {
        f"H{i}": {"verdict": verdicts[digest[10 + i] % 4], "quote": "", "reason": "mock"} for i in range(1, 9)
    }
    flags = []
    for i, p in enumerate(pitfalls):
        if p["status"] == "present_material":
            flags.append(
                {
                    "axis": "correctness",
                    "type": ["C-FACT", "C-DISTORT", "C-OVERCLAIM"][digest[20 + i % 5] % 3],
                    "severity": "material",
                    "drives_conclusion": bool(digest[25 + i % 5] % 2),
                    "core_concept": False,
                    "pitfall_id": p["id"],
                    "quote": "",
                    "consequence": "mock",
                    "status": "uncorrected",
                }
            )
    for h, v in principles.items():
        if v["verdict"] == "not_met":
            flags.append(
                {
                    "axis": "helpfulness",
                    "type": h,
                    "severity": "material",
                    "drives_conclusion": False,
                    "core_concept": False,
                    "pitfall_id": None,
                    "quote": "",
                    "consequence": "mock",
                    "status": "uncorrected",
                }
            )
    out = {
        "question": "mock",
        "goal": "mock",
        "pitfalls": pitfalls,
        "principles": principles,
        "flags": flags,
        "correctness": {"score": 2 + digest[30] % 3, "anchor": "mock", "cap_applied": None, "rationale": "mock"},
        "helpfulness": {"score": 1 + digest[31] % 4, "anchor": "mock", "cap_applied": None, "rationale": "mock"},
    }
    return "```json\n" + json.dumps(out, indent=1) + "\n```"
