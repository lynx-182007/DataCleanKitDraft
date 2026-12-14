# datacleankitdraft

An Object-Oriented Python library for tabular data cleaning, text normalization, deduplication, missing-value imputation, and schema validation.

## Installation

```bash
pip install datacleankitdraft

## UML Class Diagram
```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'primaryColor': '#DCEBFF',
    'primaryTextColor': '#163A63',
    'primaryBorderColor': '#3674B5',
    'lineColor': '#3674B5',
    'secondaryColor': '#EAF3FF',
    'tertiaryColor': '#F4F8FF',
    'background': '#FFFFFF',
    'fontFamily': 'Arial'
  },
  'class': {
    'hideEmptyMembersBox': false
  }
}}%%

classDiagram
direction TB

%% =========================
%% ABSTRACT INTERFACES
%% =========================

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

class ICleaningReport {
    <<interface>>
    +summary
    +generate_report()
    +display_report()
}

class ICleaningPipeline {
    <<interface>>
    +dataset
    +clean_data()
    +run_pipeline()
}

%% =========================
%% CONCRETE CLASSES
%% =========================

class DataSet {
    -_data
    +data
    +load_data(data)
    +get_data()
    +get_records()
    +update_data(data)
    +__len__()
    +__iter__()
    +__eq__(other)
    +__repr__()
}

class MissingValueHandler {
    -_operations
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

class TextNormalizerBatch {
    -_normalizer
    +normalizer
    +normalize_many(texts)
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

%% =========================
%% SUPPORTING CLASSES
%% =========================

class StepRecord {
    -_step_name
    -_details
    -_order
    +step_name
    +details
    +order
}

class CleaningError {
    <<exception>>
}

class DataValidationError {
    <<exception>>
}

%% =========================
%% INTERFACE IMPLEMENTATION
%% =========================

IDataSet <|.. DataSet
IMissingValueHandler <|.. MissingValueHandler
ITextNormalizer <|.. TextNormalizer
IDuplicateRemover <|.. DuplicateRemover
ISchemaValidator <|.. SchemaValidator
ICleaningReport <|.. CleaningReport
ICleaningPipeline <|.. CleaningPipeline

%% =========================
%% INHERITANCE
%% =========================

TextNormalizer <|-- PunctuationTextNormalizer
CleaningError <|-- DataValidationError

%% =========================
%% CLASS RELATIONSHIPS
%% =========================

CleaningPipeline --> DataSet : manages
CleaningPipeline --> CleaningReport : uses

CleaningPipeline ..> MissingValueHandler : executes steps
CleaningPipeline ..> TextNormalizer : executes steps
CleaningPipeline ..> DuplicateRemover : executes steps
CleaningPipeline ..> SchemaValidator : executes steps

TextNormalizerBatch --> ITextNormalizer : uses

CleaningReport *-- StepRecord : contains
```
