# datacleankitdraft

An Object-Oriented Python library for tabular data cleaning, text normalization, deduplication, missing-value imputation, and schema validation.

[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![PyPI version](https://img.shields.io/pypi/v/datacleankit?color=orange)](https://pypi.org/project/datacleankit/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-unittest-brightgreen)](tests)
[![Code style: PEP 8](https://img.shields.io/badge/code%20style-PEP%208-lightgrey)](https://peps.python.org/pep-0008/)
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
    'secondaryColor': '#EAF3FF',
    'tertiaryColor': '#F4F8FF',
    'background': '#FFFFFF',
    'fontFamily': 'Arial'
  }
}}%%

classDiagram
direction LR

%% CUSTOM EXCEPTIONS

class CleaningError {
    <<exception>>
}

class DataValidationError {
    <<exception>>
}

CleaningError <|-- DataValidationError : inherits

%% ABSTRACT INTERFACES

class IDataSet {
    <<interface>>
    +data
    +load_data(data)
    +get_data()
    +get_records()
    +update_data(data)
}

class IMissingValueHandler {
    <<interface>>
    +fill_missing(data, value)
    +drop_missing(data)
}

class ITextNormalizer {
    <<interface>>
    +trim_whitespace(text)
    +change_case(text)
    +normalize_text(text)
}

class IDuplicateRemover {
    <<interface>>
    +remove_duplicates(data)
}

class ISchemaValidator {
    <<interface>>
    +validate_columns(data, schema)
    +validate_types(data, schema)
}

class ICleaningPipeline {
    <<interface>>
    +dataset
    +clean_data()
    +run_pipeline()
}

class ICleaningReport {
    <<interface>>
    +summary
    +generate_report()
    +display_report()
}

%% MAIN CONCRETE CLASSES

class DataSet {
    -_data
    +data
    +load_data(data)
    +get_data()
    +get_records()
    +update_data(data)
}

class CleaningPipeline {
    -_dataset
    -_report
    -_steps
    +dataset
    +report
    +steps
    +add_step(step_item)
    +clean_data()
    +run_pipeline()
}

class MissingValueHandler {
    -__operations
    +detect_missing(data)
    +fill_missing(data, value)
    +drop_missing(data)
    +get_missing_summary(data)
    +get_operations()
}

class TextNormalizer {
    -_case_mode
    +case_mode
    +trim_whitespace(text)
    +change_case(text)
    +normalize_text(text)
}

class PunctuationTextNormalizer {
    +normalize_text(text)
}

class DuplicateRemover {
    -_subset
    +subset
    +remove_duplicates(data)
}

class SchemaValidator {
    +validate_columns(data, schema)
    +validate_types(data, schema)
}

class CleaningReport {
    -_steps
    -_initial_rows
    -_final_rows
    -_warnings
    -_summary
    +summary
    +initial_rows
    +final_rows
    +step_records
    +set_row_counts(initial_rows, final_rows)
    +record_step(step_name, details)
    +add_warning(message)
    +generate_report()
    +display_report()
}

%% SUPPORTING CLASS

class StepRecord {
    -_step_name
    -_details
    -_order
    +step_name
    +details
    +order
}

%% INTERFACE IMPLEMENTATION

IDataSet <|.. DataSet : implements
IMissingValueHandler <|.. MissingValueHandler : implements
ITextNormalizer <|.. TextNormalizer : implements
IDuplicateRemover <|.. DuplicateRemover : implements
ISchemaValidator <|.. SchemaValidator : implements
ICleaningPipeline <|.. CleaningPipeline : implements
ICleaningReport <|.. CleaningReport : implements

%% INHERITANCE

TextNormalizer <|-- PunctuationTextNormalizer : extends

%% PIPELINE RELATIONSHIPS

CleaningPipeline --> DataSet : manages
CleaningPipeline --> CleaningReport : uses
CleaningPipeline ..> IMissingValueHandler : uses
CleaningPipeline ..> ITextNormalizer : uses
CleaningPipeline ..> IDuplicateRemover : uses
CleaningPipeline ..> ISchemaValidator : uses

%% COMPOSITION

CleaningReport *-- StepRecord : contains
```
## Features

| Class / Component | Description |
|---|---|
| **`DataSet`** | Stores data (a pandas DataFrame or a list of dictionaries) and provides safe copies. |
| **`MissingValueHandler`** | Detects, fills (using one value or per-column values), and drops missing values. |
| **`TextNormalizer` / `PunctuationTextNormalizer`** | Trims whitespace, changes text case, and removes punctuation. |
| **`DuplicateRemover`** | Removes duplicate records across all columns or a selected subset. |
| **`SchemaValidator`** | Validates columns and value types against a defined schema. |
| **`CleaningPipeline` / `CleaningReport`** | Executes cleaning steps in order and summarizes the changes made. |
