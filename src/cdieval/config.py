"""Model configuration."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ModelSpec:
    alias: str
    id: str
    settings: dict
    timeout: int


@dataclass(frozen=True)
class Config:
    candidates: dict[str, ModelSpec]
    graders: dict[str, ModelSpec]
    fallback_prices: dict[str, dict[str, float]]

    def price(self, model_id: str) -> dict[str, float]:
        return self.fallback_prices.get(model_id, self.fallback_prices["default"])


def load_config(path: Path) -> Config:
    raw = json.loads(path.read_text(encoding="utf-8"))

    def specs(section: str) -> dict[str, ModelSpec]:
        return {
            alias: ModelSpec(alias, m["id"], m.get("settings", {}), m.get("timeout", 240))
            for alias, m in raw[section].items()
        }

    prices = {k: v for k, v in raw.get("fallback_prices_usd_per_mtok", {}).items() if not k.startswith("_")}
    prices.setdefault("default", {"input": 2.0, "output": 10.0})
    return Config(specs("candidates"), specs("graders"), prices)


def select(specs: dict[str, ModelSpec], aliases: list[str] | None) -> list[ModelSpec]:
    if not aliases:
        return list(specs.values())
    unknown = [a for a in aliases if a not in specs]
    if unknown:
        raise ValueError(f"Unknown model alias(es): {', '.join(unknown)}. Known: {', '.join(specs)}")
    return [specs[a] for a in aliases]
