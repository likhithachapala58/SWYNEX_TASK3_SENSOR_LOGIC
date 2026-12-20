
# Swynex Internship – Task 03
## Sensor Logic Validation

### 1. Project Overview
This project validates fictional sensor data using Python.
It checks missing fields, invalid numeric values, negative readings, and timestamp formats.

### 2. Tools Used
- Python 3.15.3
- Visual Studio Code
- CSV files
- PowerShell Terminal

### 3. Input Files
- practice-data (3).csv – Original practice sensor dataset.
- data-dictionary.csv – Field descriptions.
- mock-input.json – Synthetic practice data.
- empty_test.csv – Empty input test.
- constraint_test.csv – Constraint violation test.

### 4. Validation Rules
1. Required fields must not be empty.
2. Value and threshold must be numeric.
3. Negative values are treated as invalid.
4. Timestamp must follow a valid ISO date/time format.
5. Missing headers and empty files are detected.

Note: The negative-value rule is a software testing assumption, not a physical sensor specification.

### 5. Test Results

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Constraint violation | PASS |

### 6. Execution Commands

Normal input:
python src/sensor_validator.py

Empty input:
python src/sensor_validator.py input/empty_test.csv

Constraint test:
python src/sensor_validator.py input/constraint_test.csv

### 7. Limitations
- Sensor readings are fictional.
- Physical sensor operating ranges are not specified.
- Validation checks data format and selected software rules only.
- No real hardware or production sensor systems are connected.

### 8. Conclusion
The Python program successfully performed the three validation tests.
It identified valid records, detected empty input, and flagged a negative sensor reading.
