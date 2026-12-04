"""Schema validation step for enforcing expected column types and required fields."""

from __future__ import annotations

from typing import Any, Callable, Dict, List, Sequence

from .contracts import BaseCleaner, CleaningResult, StepExecutionError


class SchemaValidator(BaseCleaner):
    """Validates required columns and type constraints on dataset records."""

    def __init__(
        self,
        expected_types: Dict[str, type | tuple[type, ...]] | None = None,
        required_columns: Sequence[str] | None = None,
        coerce_types: bool = False,
        strict: bool = True,
        custom_rules: Dict[str, Callable[[Any], bool]] | None = None,
        name: str | None = None,
    ) -> None:
        super().__init__(name=name or "SchemaValidator")
        self._expected_types = dict(expected_types or {})
        self._required_columns = list(required_columns or [])
        self._coerce_types = coerce_types
        self._strict = strict
        self._custom_rules = dict(custom_rules or {})

    def _coerce(self, value: Any, target_type: type | tuple[type, ...]) -> Any:
        if value is None or isinstance(value, target_type):
            return value
        primary = target_type[0] if isinstance(target_type, tuple) else target_type
        return primary(value)

    def apply(self, records: List[Dict[str, Any]]) -> tuple[List[Dict[str, Any]], CleaningResult]:
        """Validate schema constraints; raise StepExecutionError if strict and invalid."""
        rows_before = len(records)
        if not self.enabled:
            return [dict(r) for r in records], CleaningResult(
                step_name=self.name,
                rows_before=rows_before,
                rows_after=rows_before,
                notes={"skipped": True},
            )

        errors: List[str] = []
        valid_rows: List[Dict[str, Any]] = []

        for idx, row in enumerate(records):
            row_copy = dict(row)
            row_valid = True

            for col in self._required_columns:
                if col not in row_copy or row_copy[col] is None:
                    errors.append(f"Row {idx}: missing required column '{col}'.")
                    row_valid = False

            for col, expected in self._expected_types.items():
                if col in row_copy and row_copy[col] is not None:
                    val = row_copy[col]
                    if self._coerce_types and not isinstance(val, expected):
                        try:
                            val = self._coerce(val, expected)
                            row_copy[col] = val
                        except (ValueError, TypeError):
                            errors.append(f"Row {idx}, col '{col}': cannot coerce {val!r} to {expected}.")
                            row_valid = False
                            continue
                    if not isinstance(val, expected):
                        errors.append(f"Row {idx}, col '{col}': expected {expected}, got {type(val).__name__}.")
                        row_valid = False

            for col, rule in self._custom_rules.items():
                if col in row_copy and not rule(row_copy[col]):
                    errors.append(f"Row {idx}, col '{col}': failed custom rule.")
                    row_valid = False

            if row_valid or not self._strict:
                valid_rows.append(row_copy)

        if errors and self._strict:
            raise StepExecutionError("Schema validation failed:\n" + "\n".join(errors))

        result = CleaningResult(
            step_name=self.name,
            rows_before=rows_before,
            rows_after=len(valid_rows),
            affected_columns=sorted(set(self._required_columns) | set(self._expected_types.keys())),
            notes={"errors_count": len(errors), "errors": errors},
        )
        return valid_rows, result
