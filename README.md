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
    'secondaryColor': '#EAF3FF',
    'tertiaryColor': '#F4F8FF',
    'background': '#FFFFFF',
    'fontFamily': 'Arial'
  }
}}%%

classDiagram
direction LR

%% ABSTRACT INTERFACES

class IDataSet {
    <<interface>>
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
    +clean_data()
    +run_pipeline()
}

class ICleaningReport {
    <<interface>>
    +generate_report()
    +display_report()
}

%% CONCRETE CLASSES

class DataSet {
    <<concrete class>>
    -_data
    +data
    +load_data(data)
    +get_data()
    +get_records()
    +update_data(data)
}

class MissingValueHandler {
    <<concrete class>>
    -_operations
    +detect_missing(data)
    +fill_missing(data, value)
    +drop_missing(data)
    +get_missing_summary(data)
}

class TextNormalizer {
    <<concrete class>>
    -_case_mode
    +case_mode
    +trim_whitespace(text)
    +change_case(text)
    +normalize_text(text)
}

class DuplicateRemover {
    <<concrete class>>
    -_subset
    +subset
    +remove_duplicates(data)
}

class SchemaValidator {
    <<concrete class>>
    +validate_columns(data, schema)
    +validate_types(data, schema)
}

class CleaningPipeline {
    <<concrete class>>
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
    <<concrete class>>
    -_steps
    -_initial_rows
    -_final_rows
    -_warnings
    -_summary
    +summary
    +record_step(step_name, details)
    +generate_report()
    +display_report()
}

%% MODULE INFORMATION

note for DataSet "Module: dataset.py"
note for MissingValueHandler "Module: missing_values.py"
note for TextNormalizer "Module: text_normalizer.py"
note for DuplicateRemover "Module: duplicate_remover.py"
note for SchemaValidator "Module: schema_validator.py"
note for CleaningPipeline "Module: pipeline.py"
note for CleaningReport "Module: report.py"

%% INTERFACE IMPLEMENTATION

IDataSet <|.. DataSet
IMissingValueHandler <|.. MissingValueHandler
ITextNormalizer <|.. TextNormalizer
IDuplicateRemover <|.. DuplicateRemover
ISchemaValidator <|.. SchemaValidator
ICleaningPipeline <|.. CleaningPipeline
ICleaningReport <|.. CleaningReport

%% MAIN CLASS RELATIONSHIPS

CleaningPipeline --> DataSet : manages
CleaningPipeline --> CleaningReport : uses
CleaningPipeline ..> MissingValueHandler : executes
CleaningPipeline ..> TextNormalizer : executes
CleaningPipeline ..> DuplicateRemover : executes
CleaningPipeline ..> SchemaValidator : executes
```
