"""Core data structures and types."""

from typing import TYPE_CHECKING

from promptlint.core.types import (
    AggregateScore,
    Constraint,
    EmbeddingConfig,
    EvaluationResult,
    Measure,
    ModelOutput,
    ModelSpec,
    Prompt,
    ProviderConfig,
    RunConfig,
    RunResult,
    SamplingConfig,
)

if TYPE_CHECKING:
    from promptlint.core.runner import PromptResult, SuiteResult, SuiteRunner


def __getattr__(name: str):
    # Loading core.types from an aggregator must not immediately re-import
    # the partially initialized aggregator via the runner.
    if name in {"PromptResult", "SuiteResult", "SuiteRunner"}:
        from importlib import import_module

        value = getattr(import_module("promptlint.core.runner"), name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "AggregateScore",
    "Constraint",
    "EmbeddingConfig",
    "EvaluationResult",
    "Measure",
    "ModelOutput",
    "ModelSpec",
    "Prompt",
    "ProviderConfig",
    "RunConfig",
    "RunResult",
    "SamplingConfig",
    "PromptResult",
    "SuiteResult",
    "SuiteRunner",
]
