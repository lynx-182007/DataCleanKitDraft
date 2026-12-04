import pytest

from datacleankitdraft import (
    CleaningPipeline,
    DataSet,
    DuplicateRemover,
    MissingValueImputer,
    SchemaValidator,
    StepExecutionError,
    TextNormalizer,
)


def test_pipeline_end_to_end():
    rows = [
        {"id": 1, "name": "  Jane Doe  ", "age": None},
        {"id": 1, "name": "jane doe", "age": 25},
        {"id": 2, "name": "John   Smith", "age": 30},
    ]
    ds = DataSet(rows, name="sample")
    pipe = CleaningPipeline(name="pipe").add_step(TextNormalizer(["name"])).add_step(
        MissingValueImputer(fill_values={"age": 0})
    ).add_step(DuplicateRemover(subset=["id"])).add_step(
        SchemaValidator(required_columns=["id", "name", "age"], expected_types={"id": int, "age": int})
    )

    result_ds = pipe.run(ds)
    assert len(result_ds) == 2
    assert result_ds.rows[0]["name"] == "jane doe"
    assert result_ds.rows[0]["age"] == 0
    assert len(pipe.report) == 4


def test_dataset_dunder_methods():
    ds1 = DataSet([{"x": 1}], name="a")
    ds2 = DataSet([{"x": 2}, {"x": 3}], name="b")
    assert ds1 < ds2
    merged = ds1 + ds2
    assert len(merged) == 3


def test_schema_validator_raises_on_invalid_type():
    ds = DataSet([{"age": "not-an-int"}])
    validator = SchemaValidator(expected_types={"age": int}, strict=True)
    with pytest.raises(StepExecutionError):
        validator.apply(ds.rows)
