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
direction TB

%% INTERFACES

class IDataSet {
    <<interface>>
}

class IMissingValueHandler {
    <<interface>>
}

class ITextNormalizer {
    <<interface>>
}

class IDuplicateRemover {
    <<interface>>
}

class ISchemaValidator {
    <<interface>>
}

class ICleaningPipeline {
    <<interface>>
}

class ICleaningReport {
    <<interface>>
}

%% MAIN CLASSES

class DataSet {
    +load_data(data)
    +get_data()
    +get_records()
    +update_data(data)
}

class MissingValueHandler {
    +detect_missing(data)
    +fill_missing(data, value)
    +drop_missing(data)
}

class TextNormalizer {
    +trim_whitespace(text)
    +change_case(text)
    +normalize_text(text)
}

class DuplicateRemover {
    +remove_duplicates(data)
}

class SchemaValidator {
    +validate_columns(data, schema)
    +validate_types(data, schema)
}

class CleaningPipeline {
    +add_step(step_item)
    +clean_data()
    +run_pipeline()
}

class CleaningReport {
    +record_step(step_name, details)
    +generate_report()
    +display_report()
}

%% INTERFACE IMPLEMENTATION

IDataSet <|.. DataSet : implements
IMissingValueHandler <|.. MissingValueHandler : implements
ITextNormalizer <|.. TextNormalizer : implements
IDuplicateRemover <|.. DuplicateRemover : implements
ISchemaValidator <|.. SchemaValidator : implements
ICleaningPipeline <|.. CleaningPipeline : implements
ICleaningReport <|.. CleaningReport : implements

%% MAIN CLASS RELATIONSHIPS

CleaningPipeline --> DataSet : manages
CleaningPipeline --> CleaningReport : uses
CleaningPipeline ..> MissingValueHandler : uses
CleaningPipeline ..> TextNormalizer : uses
CleaningPipeline ..> DuplicateRemover : uses
CleaningPipeline ..> SchemaValidator : uses
```
