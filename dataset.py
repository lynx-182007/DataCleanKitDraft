"""Dataset container class with encapsulation, dunder methods, and conversion helpers."""

from __future__ import annotations

import copy
from typing import Any, Dict, Iterable, Iterator, List, Sequence

from .contracts import CleaningResult


class DataSet:
    """Encapsulates tabular records as a list of dictionaries with audit history."""

    def __init__(self, rows: Sequence[Dict[str, Any]] | None = None, name: str = "dataset") -> None:
        self._name = name
        self._rows: List[Dict[str, Any]] = [copy.deepcopy(dict(r)) for r in (rows or [])]
        self._history: List[CleaningResult] = []

    @property
    def name(self) -> str:
        """Return dataset name."""
        return self._name

    @property
    def rows(self) -> List[Dict[str, Any]]:
        """Return a defensive deep copy of the dataset rows."""
        return copy.deepcopy(self._rows)

    @property
    def history(self) -> List[CleaningResult]:
        """Return recorded cleaning step results."""
        return list(self._history)

    @property
    def columns(self) -> List[str]:
        """Return ordered unique column names across all rows."""
        seen: set[str] = set()
        ordered: List[str] = []
        for row in self._rows:
            for key in row.keys():
                if key not in seen:
                    seen.add(key)
                    ordered.append(key)
        return ordered

    def update_rows(self, new_rows: Sequence[Dict[str, Any]], result: CleaningResult | None = None) -> None:
        """Replace internal rows safely and optionally record a CleaningResult."""
        self._rows = [copy.deepcopy(dict(r)) for r in new_rows]
        if result is not None:
            self._history.append(result)

    def add_row(self, row: Dict[str, Any]) -> None:
        """Append a single record to the dataset."""
        self._rows.append(copy.deepcopy(dict(row)))

    def head(self, n: int = 5) -> List[Dict[str, Any]]:
        """Return the first n rows as copies."""
        return copy.deepcopy(self._rows[: max(0, n)])

    def to_dataframe(self) -> Any:
        """Convert dataset rows to a pandas DataFrame if pandas is installed."""
        try:
            import pandas as pd  # type: ignore
        except ImportError as exc:
            raise ImportError("Install 'pandas' to use to_dataframe().") from exc
        return pd.DataFrame(self._rows)

    @classmethod
    def from_dataframe(cls, df: Any, name: str = "dataframe") -> "DataSet":
        """Construct a DataSet from a pandas DataFrame."""
        records = df.to_dict(orient="records")
        return cls(rows=records, name=name)

    def __len__(self) -> int:
        return len(self._rows)

    def __iter__(self) -> Iterator[Dict[str, Any]]:
        return iter(self.rows)

    def __add__(self, other: "DataSet") -> "DataSet":
        if not isinstance(other, DataSet):
            return NotImplemented
        combined = list(self._rows) + list(other._rows)
        return DataSet(rows=combined, name=f"{self._name}+{other._name}")

    def __lt__(self, other: "DataSet") -> bool:
        if not isinstance(other, DataSet):
            return NotImplemented
        return len(self._rows) < len(other._rows)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, DataSet):
            return NotImplemented
        return self._rows == other._rows

    def __repr__(self) -> str:
        return f"DataSet(name={self._name!r}, rows={len(self._rows)}, cols={len(self.columns)})"
