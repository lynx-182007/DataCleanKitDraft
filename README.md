# DataCleanKit

DataCleanKit is an object-oriented Python library for cleaning, normalizing,
deduplicating, validating, and reporting on tabular data.

[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![PyPI version](https://img.shields.io/pypi/v/datacleankit?color=orange)](https://pypi.org/project/datacleankit/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-unittest-brightgreen)](tests)
[![Code style: PEP 8](https://img.shields.io/badge/code%20style-PEP%208-lightgrey)](https://peps.python.org/pep-0008/)
## Features

| Class / Component | Description |
|---|---|
| **`DataSet`** | Stores data (a pandas DataFrame or a list of dictionaries) and provides safe copies. |
| **`MissingValueHandler`** | Detects, fills (using one value or per-column values), and drops missing values. |
| **`TextNormalizer` / `PunctuationTextNormalizer`** | Trims whitespace, changes text case, and removes punctuation. |
| **`DuplicateRemover`** | Removes duplicate records across all columns or a selected subset. |
| **`SchemaValidator`** | Validates columns and value types against a defined schema. |
| **`CleaningPipeline` / `CleaningReport`** | Executes cleaning steps in order and summarizes the changes made. |

## Requirements

- Python 3.10+
- pandas 2.0+

## Installation

From PyPI:

```bash
pip install datacleankit
```

From the project root (main):

```bash
python -m pip install -e .
```

> On Windows you can use `py` instead of `python`.


## Quick start

```python
import pandas as pd
from datacleankit import (
    CleaningPipeline, DataSet, DuplicateRemover, MissingValueHandler,
)

data = pd.DataFrame({
    "name": ["Ana", "Ana", "Ben"],
    "age": [None, None, 20],
})

pipeline = CleaningPipeline(DataSet(data))
pipeline.add_step((MissingValueHandler(), 0))   # fill every missing value with 0
pipeline.add_step(DuplicateRemover())           # drop duplicate rows

print(pipeline.clean_data())
# [{'name': 'Ana', 'age': 0}, {'name': 'Ben', 'age': 20.0}]   (pandas stores the column as float)
```

`DataSet` accepts a DataFrame or a list of dictionaries. The cleaning
components work on lists of dictionaries; `CleaningPipeline` converts between
the two for you (missing values become `None`).

### Pipeline steps

`add_step` takes a component, or a `(component, option)` tuple:

| Component | Option | Meaning |
|---|---|---|
| `MissingValueHandler` | *(none)* | drop rows with missing values |
| `MissingValueHandler` | a value, or `{column: value}` | fill missing values |
| `TextNormalizer` | `"trim"`, `"case"` or `"normalize"` (default) | what to apply to string values |
| `DuplicateRemover` | – | remove duplicates |
| `SchemaValidator` | `{column: type}` (required) | validate columns and types |

### Using a component on its own

```python
from datacleankit import TextNormalizer, PunctuationTextNormalizer

TextNormalizer("title").normalize_text("  hello   WORLD ")        # 'Hello World'
PunctuationTextNormalizer().normalize_text("Hi, there!!")          # 'hi there'
```

### Reports

```python
from datacleankit import CleaningReport
report = CleaningReport()
CleaningPipeline(DataSet(data), report=report).add_step(DuplicateRemover()).run_pipeline()
```

> Tip: pandas turns integer columns that contain missing values into floats.
> If a schema expects `int`, use a nullable integer column
> (`pd.array([1, None], dtype="Int64")`) – see `examples/demo.py`.

## Object-oriented design

| Concept | Where |
|---|---|
| Classes | `DataSet`, `MissingValueHandler`, `TextNormalizer`, `DuplicateRemover`, `SchemaValidator`, `CleaningPipeline`, `CleaningReport`, `StepRecord` |
| Encapsulation | private/protected attributes with properties (`DataSet.data`, `TextNormalizer.case_mode`, `DuplicateRemover.subset`, `CleaningReport.step_records`) |
| Inheritance | every component implements an abstract contract in `contracts.py`; `PunctuationTextNormalizer(TextNormalizer)` |
| Polymorphism | `PunctuationTextNormalizer.normalize_text` overrides the parent; the pipeline treats all components through their contracts |
| Dunder methods | `__repr__`, `__eq__`, `__lt__`, `__len__`, `__iter__` |
| Composition | `CleaningPipeline` contains a `DataSet`, a `CleaningReport` and its steps |

## Run the demonstration

```bash
python examples/demo.py
```

## Run tests

```bash
python -m pip install -e .
python -m pytest -v
```

## Project layout

```text
DataCleanKit/
├── datacleankit/       # Library source
├── tests/              # Unit and integration tests
├── examples/           # Demonstration scripts
├── README.md
├── pyproject.toml
└── LICENSE
```

## Class Diagram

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

## Authors

| DS2C- G6   |
| :-------- |
| Eduria    |
| Katipunan |
| Lingcong  |
| Macaranas |
| Ubsuban   |

## License

MIT – see [LICENSE](LICENSE).


## Usage

DataCleanKit provides reusable classes for cleaning and preprocessing tabular data. Users can apply individual components or combine them using `CleaningPipeline` to perform multiple cleaning operations in sequence.

### Importing the Library

```python
import pandas as pd

from datacleankit import (
    DataSet,
    MissingValueHandler,
    TextNormalizer,
    PunctuationTextNormalizer,
    DuplicateRemover,
    SchemaValidator,
    CleaningPipeline,
    CleaningReport
)
```

### Sample Dataset

The following example uses a simple student dataset containing missing values and duplicate records.

```python
data = pd.DataFrame({
    "name": ["  ANA ", "Ben", "  ANA "],
    "city": ["Manila", None, "Manila"],
    "age": [20, 21, 20]
})

print(data)
```

### 1. Working with DataSet

The `DataSet` class stores the dataset and provides methods for accessing and updating records.

```python
# Initialize DataSet
dataset = DataSet(data)

# Access the dataset
print(dataset.get_data())

# Get records as a list of dictionaries
print(dataset.get_records())
```

### 2. Handling Missing Values

The `MissingValueHandler` class detects, fills, and removes missing values.

```python
# Initialize MissingValueHandler
handler = MissingValueHandler()

# Detect missing values
print(handler.detect_missing(data.to_dict("records")))

# Fill missing values
cleaned_data = handler.fill_missing(
    data.to_dict("records"),
    {"city": "Unknown"}
)

# Display cleaned data
print(cleaned_data)
```

### 3. Normalizing Text

The `TextNormalizer` class trims whitespace and standardizes text formatting. The `PunctuationTextNormalizer` subclass also removes punctuation.

```python
# Standard text normalization
normalizer = TextNormalizer("title")

print(normalizer.normalize_text("  hello   WORLD "))

# Punctuation normalization
punctuation_normalizer = PunctuationTextNormalizer()

print(punctuation_normalizer.normalize_text("Hello, World!!"))
```

### 4. Removing Duplicate Records

The `DuplicateRemover` class removes duplicate records from a dataset. It can also use a selected subset of columns.

```python
# Initialize DuplicateRemover
remover = DuplicateRemover()

# Remove duplicate records
unique_data = remover.remove_duplicates(
    data.to_dict("records")
)

print(unique_data)
```

### 5. Validating the Data Schema

The `SchemaValidator` class checks whether the dataset contains the required columns and whether their values match the expected data types.

```python
# Initialize SchemaValidator
validator = SchemaValidator()

# Define the expected schema
schema = {
    "name": str,
    "city": str,
    "age": int
}

# Validate columns and data types
validator.validate_columns(
    data.to_dict("records"), schema
)

validator.validate_types(
    data.to_dict("records"), schema
)
```

### 6. Using the CleaningPipeline

The `CleaningPipeline` class combines different cleaning components and executes them in sequence. This allows users to perform multiple preprocessing operations through one workflow.

```python
# Initialize the pipeline
pipeline = CleaningPipeline(DataSet(data))

# Add cleaning steps
pipeline.add_step((MissingValueHandler(), {"city": "Unknown"}))
pipeline.add_step((TextNormalizer(), "normalize"))
pipeline.add_step(DuplicateRemover())

# Execute the cleaning process
cleaned_data = pipeline.clean_data()

print(cleaned_data)
```

### 7. Generating a Cleaning Report

The `CleaningReport` class records and summarizes the cleaning operations performed by the pipeline.

```python
# Initialize a cleaning report
report = CleaningReport()

# Attach the report to the pipeline
pipeline = CleaningPipeline(
    DataSet(data),
    report=report
)

# Add a cleaning step
pipeline.add_step(DuplicateRemover())

# Run the pipeline
pipeline.run_pipeline()

# Generate and display the report
print(report.generate_report())
report.display_report()
```

### Complete Demonstration

To see the different components working together, run the demonstration script included in the project:

```bash
python examples/demo.py
```

This example demonstrates how DataCleanKit organizes data cleaning operations into a reusable workflow using object-oriented programming.
