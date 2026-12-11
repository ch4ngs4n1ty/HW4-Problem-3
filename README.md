# Job Selection with 0/1 Knapsack
**Python · Dynamic programming · Coursework**

Select a subset of jobs under a fixed capacity of **4,380 days**. Each job has a priority and duration; its value is `priority × duration`. A two-dimensional dynamic-programming table finds the best value, and a second table records choices for backtracking.

## Run

Python 3; no third-party dependencies.

```bash
python3 hw4-3.py sample_input.txt
```

The script writes `output.txt` in the current directory, replacing an existing file. With no argument it reads `sample_input.txt`.

## Input and output

The first input line is the number of jobs. Each following line is `priority,days`.

The output starts with the number of selected jobs, followed by their **zero-based indices in descending order**. The implementation uses these indices directly; the nearby source comment mentioning an offset does not match its behavior.

[Sample input](sample_input.txt) · [Reference output](sample_output.txt) · [Implementation](hw4-3.py)

## Technical notes

Time and memory are both `O(n × capacity)`. A strict greater-than comparison keeps the previous solution on a value tie. Inputs are assumed to be valid; there is no general command-line capacity option or comprehensive validation.

The original assignment algorithm and output convention are preserved.
