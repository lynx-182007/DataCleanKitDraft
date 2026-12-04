"""Pipeline orchestrator using composition over BaseCleaner steps and CleaningReport."""

from __future__ import annotations

from typing import Iterable, List

from .contracts import BaseCleaner
from .dataset import DataSet
from .report import CleaningReport


class CleaningPipeline:
    """Executes a sequence of BaseCleaner steps on a DataSet and records a report."""

    def __init__(self, steps: Iterable[BaseCleaner] | None = None, name: str = "CleaningPipeline") -> None:
        self._name = name
        self._steps: List[BaseCleaner] = list(steps or [])
        self._report = CleaningReport(dataset_name=name)

    @property
    def name(self) -> str:
        """Return pipeline name."""
        return self._name

    @property
    def steps(self) -> List[BaseCleaner]:
        """Return a shallow copy of pipeline steps."""
        return list(self._steps)

    @property
    def report(self) -> CleaningReport:
        """Return the pipeline's CleaningReport instance."""
        return self._report

    def add_step(self, step: BaseCleaner) -> "CleaningPipeline":
        """Append a cleaning step and return self for method chaining."""
        if not isinstance(step, BaseCleaner):
            raise TypeError("Step must be an instance of BaseCleaner.")
        self._steps.append(step)
        return self

    def run(self, dataset: DataSet) -> DataSet:
        """Execute all steps sequentially on a copy/stream of dataset rows."""
        self._report = CleaningReport(dataset_name=f"{self._name}:{dataset.name}")
        current_rows = dataset.rows

        for step in self._steps:
            current_rows, result = step.apply(current_rows)
            self._report.add_result(result)

        final_rows = current_rows
        output_ds = DataSet(rows=final_rows, name=f"{dataset.name}_cleaned")
        for res in self._report._results:
            output_ds.update_rows(output_ds.rows, result=res)
        return output_ds

    def __len__(self) -> int:
        return len(self._steps)

    def __repr__(self) -> str:
        return f"CleaningPipeline(name={self._name!r}, steps={len(self._steps)})"
