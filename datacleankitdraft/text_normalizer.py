"""Text normalization cleaning step."""

from __future__ import annotations

import re
from typing import Any, Dict, List, Sequence

from .contracts import BaseCleaner, CleaningResult


class TextNormalizer(BaseCleaner):
    """Normalizes string fields (whitespace, casing, and punctuation cleanup)."""

    def __init__(
        self,
        columns: Sequence[str],
        lowercase: bool = True,
        strip_whitespace: bool = True,
        collapse_spaces: bool = True,
        name: str | None = None,
    ) -> None:
        super().__init__(name=name or "TextNormalizer")
        self._columns = list(columns)
        self._lowercase = lowercase
        self._strip_whitespace = strip_whitespace
        self._collapse_spaces = collapse_spaces

    def _clean_text(self, value: Any) -> Any:
        if not isinstance(value, str):
            return value
        text = value
        if self._strip_whitespace:
            text = text.strip()
        if self._collapse_spaces:
            text = re.sub(r"\s+", " ", text)
        if self._lowercase:
            text = text.lower()
        return text

    def apply(self, records: List[Dict[str, Any]]) -> tuple[List[Dict[str, Any]], CleaningResult]:
        """Normalize text in configured columns."""
        rows_before = len(records)
        if not self.enabled:
            return [dict(r) for r in records], CleaningResult(
                step_name=self.name,
                rows_before=rows_before,
                rows_after=rows_before,
                notes={"skipped": True},
            )

        modified_cells = 0
        output: List[Dict[str, Any]] = []
        for row in records:
            new_row = dict(row)
            for col in self._columns:
                if col in new_row:
                    original = new_row[col]
                    cleaned_val = self._clean_text(original)
                    if cleaned_val != original:
                        modified_cells += 1
                    new_row[col] = cleaned_val
            output.append(new_row)

        result = CleaningResult(
            step_name=self.name,
            rows_before=rows_before,
            rows_after=len(output),
            affected_columns=list(self._columns),
            notes={"modified_cells": modified_cells},
        )
        return output, result
