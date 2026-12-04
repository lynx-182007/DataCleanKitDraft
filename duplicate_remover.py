"""Duplicate record removal step."""

from __future__ import annotations

import json
from typing import Any, Dict, List, Sequence

from .contracts import BaseCleaner, CleaningResult


def _row_key(row: Dict[str, Any], subset: Sequence[str] | None) -> str:
    """Create a deterministic hashable key for a row or column subset."""
    target = {k: row.get(k) for k in subset} if subset else row
    return json.dumps(target, sort_keys=True, default=str)


class DuplicateRemover(BaseCleaner):
    """Removes exact or subset-based duplicate rows while preserving order."""

    def __init__(
        self,
        subset: Sequence[str] | None = None,
        keep: str = "first",
        name: str | None = None,
    ) -> None:
        if keep not in {"first", "last"}:
            raise ValueError("keep must be either 'first' or 'last'.")
        super().__init__(name=name or "DuplicateRemover")
        self._subset = list(subset) if subset else None
        self._keep = keep

    def apply(self, records: List[Dict[str, Any]]) -> tuple[List[Dict[str, Any]], CleaningResult]:
        """Deduplicate rows based on subset keys and keep policy."""
        rows_before = len(records)
        if not self.enabled:
            return [dict(r) for r in records], CleaningResult(
                step_name=self.name,
                rows_before=rows_before,
                rows_after=rows_before,
                notes={"skipped": True},
            )

        seen: set[str] = set()
        if self._keep == "first":
            kept: List[Dict[str, Any]] = []
            for row in records:
                key = _row_key(row, self._subset)
                if key not in seen:
                    seen.add(key)
                    kept.append(dict(row))
        else:
            reversed_kept: List[Dict[str, Any]] = []
            for row in reversed(records):
                key = _row_key(row, self._subset)
                if key not in seen:
                    seen.add(key)
                    reversed_kept.append(dict(row))
            kept = list(reversed(reversed_kept))

        cols = self._subset or (list(records[0].keys()) if records else [])
        result = CleaningResult(
            step_name=self.name,
            rows_before=rows_before,
            rows_after=len(kept),
            affected_columns=cols,
            notes={"duplicates_removed": rows_before - len(kept), "keep": self._keep},
        )
        return kept, result
