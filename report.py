"""Reporting utility class composed into pipelines and datasets."""

from __future__ import annotations

from typing import List

from .contracts import CleaningResult


class CleaningReport:
    """Generates human-readable summaries of cleaning step results."""

    def __init__(self, dataset_name: str = "dataset") -> None:
        self._dataset_name = dataset_name
        self._results: List[CleaningResult] = []

    def add_result(self, result: CleaningResult) -> None:
        """Append a step CleaningResult to the report."""
        self._results.append(result)

    @property
    def total_steps(self) -> int:
        """Return total number of recorded steps."""
        return len(self._results)

    def summary_text(self) -> str:
        """Return a formatted text summary of all cleaning steps."""
        lines = [f"=== Cleaning Report: {self._dataset_name} ==="]
        if not self._results:
            lines.append("No steps executed.")
            return "\n".join(lines)

        for idx, res in enumerate(self._results, start=1):
            lines.append(
                f"{idx}. {res.step_name}: {res.rows_before} -> {res.rows_after} rows "
                f"(removed: {res.rows_removed}, cols: {res.affected_columns}, notes: {res.notes})"
            )
        return "\n".join(lines)

    def __len__(self) -> int:
        return len(self._results)

    def __repr__(self) -> str:
        return f"CleaningReport(dataset={self._dataset_name!r}, steps={len(self._results)})"
