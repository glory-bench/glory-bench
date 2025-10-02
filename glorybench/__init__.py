"""
Glory-bench: A Robust LLM Evaluation Framework

A comprehensive benchmarking framework for evaluating LLMs with:
- Multi-prompt variation testing
- Temperature sweeping
- Multi-metric evaluation
- Provider-based architecture for easy model integration
"""

__version__ = "0.1.0"

from glorybench.core.base_model import BaseModel, ModelResponse
from glorybench.core.task import Task
from glorybench.core.runner import BenchmarkRunner
from glorybench.evaluation.judge import Judge, EvaluationResult
from glorybench.models import load_model

__all__ = [
    "BaseModel",
    "ModelResponse",
    "Task",
    "BenchmarkRunner",
    "Judge",
    "EvaluationResult",
    "load_model",
]

