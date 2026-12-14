# datacleankitdraft

An Object-Oriented Python library for tabular data cleaning, text normalization, deduplication, missing-value imputation, and schema validation.

## Installation

```bash
pip install datacleankitdraft
```

## UML Class Diagram

```mermaid
%%{init: {
  'theme': 'base',
  'flowchart': {
    'curve': 'linear'
  },
  'themeVariables': {
    'primaryColor': '#DCEBFF',
    'primaryTextColor': '#163A63',
    'primaryBorderColor': '#3674B5',
    'lineColor': '#3674B5',
    'background': '#FFFFFF',
    'fontFamily': 'Arial'
  }
}}%%

classDiagram
direction LR

class DataSet {
    <<concrete class>>
    -_data
    +data
    +load_data(data)
    +get_data()
    +get_records()
    +update_data(data)
}

class CleaningPipeline {
    <<concrete class>>
    -_dataset
    -_report
    -_steps
    +add_step(step_item)
    +clean_data()
    +run_pipeline()
}

class MissingValueHandler {
    <<concrete class>>
    +detect_missing(data)
    +fill_missing(data, value)
    +drop_missing(data)
    +get_missing_summary(data)
}

class TextNormalizer {
    <<concrete class>>
    -_case_mode
    +trim_whitespace(text)
    +change_case(text)
    +normalize_text(text)
}

class DuplicateRemover {
    <<concrete class>>
    -_subset
    +remove_duplicates(data)
}

class SchemaValidator {
    <<concrete class>>
    +validate_columns(data, schema)
    +validate_types(data, schema)
}

class CleaningReport {
    <<concrete class>>
    -_steps
    -_initial_rows
    -_final_rows
    +record_step(step_name, details)
    +generate_report()
    +display_report()
}

note for DataSet "Module: dataset.py"
note for CleaningPipeline "Module: pipeline.py"
note for MissingValueHandler "Module: missing_values.py"
note for TextNormalizer "Module: text_normalizer.py"
note for DuplicateRemover "Module: duplicate_remover.py"
note for SchemaValidator "Module: schema_validator.py"
note for CleaningReport "Module: report.py"

CleaningPipeline --> DataSet : manages
CleaningPipeline --> CleaningReport : uses
CleaningPipeline ..> MissingValueHandler : executes
CleaningPipeline ..> TextNormalizer : executes
CleaningPipeline ..> DuplicateRemover : executes
CleaningPipeline ..> SchemaValidator : executes
```
