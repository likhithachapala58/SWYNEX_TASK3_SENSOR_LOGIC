
# Sensor Logic Validation – Test Report

## Objective
To verify that the sensor validation program handles normal, empty, and invalid input correctly.

## Test Summary

| Test ID | Description | Status |
|---|---|---|
| T01 | Normal input (24 records) | PASS |
| T02 | Empty input | PASS |
| T03 | Negative sensor reading | PASS |

## Observations

- T01: All 24 records were accepted by the selected validation rules.
- T02: The program detected an empty CSV file.
- T03: The program identified TEST-001 as INVALID because its value was negative.

## Conclusion
All three test scenarios produced the expected results.

## Assumption
Negative sensor readings are treated as invalid for this software test. This is not a hardware-specific operating limit.
