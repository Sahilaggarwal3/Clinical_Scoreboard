# Excel to JSON Converter – Clinic Scoreboard

## Overview

This project converts a complex, real-world Excel scoreboard into a clean, structured, and **queryable JSON format**.

The source file (`Scoreboard Test.xlsx`) contains:

* Merged headers
* Duplicate/unnamed columns
* Metadata rows (Focus, Source, Role)
* Mixed data and formatting inconsistencies

The goal was not just to preserve data, but to transform it into a format that is immediately usable for:

* Analytics
* Dashboards
* APIs
* Machine learning pipelines

---

## How to Run

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Place the Excel file in the same directory:

```
Scoreboard Test.xlsx
```

3. Run the script:

```
python3 convert.py
```

4. Output will be generated:

```
output.json
```

---

## JSON Structure

The output is designed using a **normalized (long-format) structure**.

### Example:

```json
{
  "metadata": {
    "Total Revenue - All Services": {
      "focus": "Financial",
      "source": "EMR",
      "role": "J"
    }
  },
  "data": [
    {
      "date": "2026-02-16",
      "metric": "Total Revenue - All Services",
      "value": 40454.28
    }
  ]
}
```

---

## Design Decisions

### 1. Normalized Data Format (Key Decision)

Instead of keeping Excel’s wide format:

| Date | Revenue | Calls | Bookings |

The data is transformed into:

```
(date, metric, value)
```

This improves:

* Query flexibility
* Compatibility with BI tools
* Scalability for large datasets

---

### 2. Metadata Extraction

Rows such as:

* Focus
* Source
* Role

are extracted and mapped to each metric:

```json
"Total Revenue": {
  "focus": "Financial",
  "source": "EMR"
}
```

This allows filtering and grouping by business context.

---

### 3. Handling Merged Headers

Excel merged headers create multi-level column indexes.

Approach:

* Flatten headers into readable strings
* Remove "Unnamed" artifacts
* Normalize spacing

Example:

```
("Unnamed", "Total Revenue") → "Total Revenue"
```

---

### 4. Duplicate Columns

Merged structures sometimes produce duplicate column names.

Solution:

* Enforced uniqueness by appending suffixes

Example:

```
Revenue → Revenue_1 → Revenue_2
```

This prevents ambiguity during data processing.

---

### 5. Data Cleaning

* Removed empty rows and columns
* Skipped non-date rows
* Converted dates to ISO format (`YYYY-MM-DD`)
* Preserved numeric and string values
* Handled Excel errors (e.g., `#REF!`) as raw values

---

### 6. Formula Handling

Excel formulas are not preserved directly.

Instead:

* Computed values are extracted via pandas
* This ensures the JSON reflects actual results

Trade-off:

* Formula logic is lost
* But data becomes immediately usable

---

## Trade-offs

| Decision                   | Benefit         | Trade-off                       |
| -------------------------- | --------------- | ------------------------------- |
| Normalize data             | Easier querying | Larger JSON size                |
| Drop empty columns         | Cleaner output  | Potential hidden structure loss |
| Flatten headers            | Simpler keys    | Loss of hierarchy               |
| Convert formulas to values | Usable data     | No formula trace                |

---

## If I Had More Time

* Preserve original Excel hierarchy as nested groups
* Add schema validation for metrics
* Build a CLI (input/output arguments)
* Add unit tests for edge cases
* Handle Excel formulas as metadata
* Group metrics by category (Financial, Marketing, etc.)

---

## Summary

This solution focuses on **data usability over raw fidelity**.

Instead of exporting Excel as-is, the script:

* Interprets structure
* Cleans inconsistencies
* Produces a normalized dataset

The result is a JSON format that is immediately usable for downstream systems and analysis.
