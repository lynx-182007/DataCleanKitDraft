"""Missing value handling step."""

from __future__ import annotations

from typing import Any, Dict, List, Sequence

from .contracts import BaseCleaner, CleaningResult


def _is_missing(value: Any) -> bool:
    """Return True if a value represents missing data."""
    if value is None:
        return True
    if isinstance(value, float) and value != value:  # NaN check without math/numpy
        return True
    if isinstance(value, str) and value.strip() == "":
        return True
    return False


class MissingValueImputer(BaseCleaner):
    """Imputes or drops rows with missing values across target columns."""

    def __init__(
        self,
        fill_values: Dict[str, Any] | None = None,
        drop_if_missing: Sequence[str] | None = None,
        default_fill: Any = None,
        name: str | None = None,
    ) -> None:
        super().__init__(name=name or "MissingValueImputer")
        self._fill_values: Dict[str, Any] = dict(fill_values or {})
        self._drop_cols: set[str] = set(drop_if_missing or [])
        self._default_fill = default_fill

    def apply(self, records: List[Dict[str, Any]]) -> tuple[List[Dict[str, Any]], CleaningResult]:
        """Apply missing value imputation or row dropping."""
        rows_before = len(records)
        if not self.enabled:
            return [dict(r) for r in records], CleaningResult(
                step_name=self.name,
                rows_before=rows_before,
                rows_after=rows_before,
                notes={"skipped": True},
            )

        cleaned: List[Dict[str, Any]] = []
        imputed_count = 0
        dropped_count = 0
        affected_cols: set[str] = set()

        for row in records:
            row_copy = dict(row)
            if any(_is_missing(row_copy.get(col)) for col in self._drop_cols):
                dropped_count += 1
                continue

            all_cols = set(row_copy.keys()) | set(self._fill_values.keys())
            for col in all_cols:
                if _is_missing(row_copy.get(col)):
                    if col in self._fill_values:
                        row_copy[col] = self._fill_values[col]
                        imputed_count += 1
                        affected_cols.add(col)
                    elif self._default_fill is not None:
                        row_copy[col] = self._default_fill
                        imputed_count += 1
                        affected_cols.add(col)

            cleaned.append(row_copy)

        result = CleaningResult(
            step_name=self.name,
            rows_before=rows_before,
            rows_after=len(cleaned),
            affected_columns=sorted(affected_cols | self._drop_cols),
            notes={"imputed_cells": imputed_count, "dropped_rows": dropped_count},
        )
        return cleaned, result
