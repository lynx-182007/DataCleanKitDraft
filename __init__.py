"""datacleankitdraft: An OOP Python library for structured data cleaning."""

from .contracts import BaseCleaner, CleaningResult, StepExecutionError
from .dataset import DataSet
from .duplicate_remover import DuplicateRemover
from .missing_values import MissingValueImputer
from .pipeline import CleaningPipeline
from .report import CleaningReport
from .schema_validator import SchemaValidator
from .text_normalizer import TextNormalizer

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "BaseCleaner",
    "CleaningResult",
    "StepExecutionError",
    "DataSet",
    "DuplicateRemover",
    "MissingValueImputer",
    "CleaningPipeline",
    "CleaningReport",
    "SchemaValidator",
    "TextNormalizer",
]
