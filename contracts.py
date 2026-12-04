"""Contracts, exceptions, and abstract base classes for datacleankitdraft."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List


class StepExecutionError(Exception):
    """Raised when a cleaning or validation step fails during execution."""


@dataclass
class CleaningResult:
    """Stores outcome metadata for a single step execution."""

    step_name: str
    rows_before: int
    rows_after: int
    affected_columns: List[str] = field(default_factory=list)
    notes: Dict[str, Any] = field(default_factory=dict)

    @property
    def rows_removed(self) -> int:
        """Return number of rows removed (can be negative if rows expanded)."""
        return self.rows_before - self.rows_after


class BaseCleaner(ABC):
    """Abstract base class for all data-cleaning and validation steps."""

    def __init__(self, name: str | None = None, enabled: bool = True) -> None:
        self._name = name or self.__class__.__name__
        self._enabled = bool(enabled)

    @property
    def name(self) -> str:
        """Return the human-readable name of this step."""
        return self._name

    @property
    def enabled(self) -> bool:
        """Return whether this step is active."""
        return self._enabled

    @enabled.setter
    def enabled(self, value: bool) -> None:
        self._enabled = bool(value)

    @abstractmethod
    def apply(self, records: List[Dict[str, Any]]) -> tuple[List[Dict[str, Any]], CleaningResult]:
        """Apply the step to a list of row dictionaries and return updated rows + result."""

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self._name!r}, enabled={self._enabled!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BaseCleaner):
            return NotImplemented
        return (
            self.__class__ is other.__class__
            and self._name == other._name
            and self._enabled == other._enabled
        )
