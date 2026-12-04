import unittest

from datacleankitdraft import (
    CleaningPipeline,
    DataSet,
    DuplicateRemover,
    MissingValueImputer,
    SchemaValidator,
    StepExecutionError,
    TextNormalizer,
)


class TestDataCleanKitDraft(unittest.TestCase):
    def test_pipeline_end_to_end(self):
        rows = [
            {"id": 1, "name": "  Jane Doe  ", "age": None},
            {"id": 1, "name": "jane doe", "age": 25},
            {"id": 2, "name": "John   Smith", "age": 30},
        ]
        ds = DataSet(rows, name="sample")
        pipe = (
            CleaningPipeline(name="pipe")
            .add_step(TextNormalizer(["name"]))
            .add_step(MissingValueImputer(fill_values={"age": 0}))
            .add_step(DuplicateRemover(subset=["id"]))
            .add_step(
                SchemaValidator(
                    required_columns=["id", "name", "age"],
                    expected_types={"id": int, "age": int},
                )
            )
        )

        result_ds = pipe.run(ds)
        self.assertEqual(len(result_ds), 2)
        self.assertEqual(result_ds.rows[0]["name"], "jane doe")
        self.assertEqual(result_ds.rows[0]["age"], 0)
        self.assertEqual(len(pipe.report), 4)

    def test_dataset_dunder_methods(self):
        ds1 = DataSet([{"x": 1}], name="a")
        ds2 = DataSet([{"x": 2}, {"x": 3}], name="b")
        self.assertLess(ds1, ds2)
        merged = ds1 + ds2
        self.assertEqual(len(merged), 3)

    def test_schema_validator_raises_on_invalid_type(self):
        ds = DataSet([{"age": "not-an-int"}])
        validator = SchemaValidator(expected_types={"age": int}, strict=True)
        with self.assertRaises(StepExecutionError):
            validator.apply(ds.rows)


if __name__ == "__main__":
    unittest.main()
