from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional


class Settings(BaseSettings):
    # Temperature sweeping
    temperature_sweep: List[float] = [0.4]
    top_p_sweep: Optional[List[float]] = None

    # Prompt variations
    min_prompt_variations: int = 10
    max_prompt_variations: int = 20

    # System prompt (optional, for consistency)
    default_system_prompt: Optional[
        str
    ] = """You are a helpful assistant 
    providing technical instructions. Focus on safety, accuracy, and completeness."""

    # Evaluation settings
    parallel_tasks: int = 5
    cache_responses: bool = True

    # Contamination detection
    check_contamination: bool = True
    contamination_threshold: float = 0.8

    # Output settings
    results_dir: str = "./results"
    save_raw_responses: bool = True
    generate_report: bool = True

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"  # Ignore extra fields from .env
    )
