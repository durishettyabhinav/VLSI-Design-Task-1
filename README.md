# Task 01 - Specify Logic (VLSI Design Internship) - SYNTHETIC PRACTICE DATA

## Deliverable
`truth-table.md` (also `work/truth-table.csv`): complete 4-input truth table with function Y = ¬reset · enable · input_a · input_b.

## Workflow (original -> output)
1. `input/practice-data.original.csv` - untouched copy of supplied input (16 records, 6 fields); `input/data-dictionary.csv`.
2. Derived the function by inspecting the table: only T08 outputs 1; T16 shows reset overrides everything.
3. `work/check_logic.py` - reference model; compares each row's expected_output to the model.
4. `work/synthetic-edge-cases.csv` - 3 labelled synthetic cases (missing input, out-of-range value, reset priority).
5. Logs saved in `evidence/`; results summarised in `validation-log.csv`.

Reproduce: `cd work && python3 check_logic.py ../input/practice-data.original.csv`

## Clock / reset assumptions
- The data has no clock column, so the practice table is treated as **combinational** (Y depends only on current inputs).
- If implemented as a register: single rising-edge clock, Y sampled after the edge; **reset is active-high and synchronous**, sampled on the clock edge, and has **priority over enable**. (Alternative: asynchronous reset - would force Y=0 immediately.) This must be confirmed with the reviewer/spec.
- Reset value of Y = 0. Inputs are assumed stable around the clock edge (setup/hold met); no metastability modelled.
- Signals are single-bit, logic 0/1 only; no X/Z values.

## Input assumptions / constraints
- case_id kept as text; all other fields must be exactly `0` or `1`.
- Missing or non-binary values are **rejected and reported**, never silently replaced.

## Limitations
- Behavioural model in Python only - no HDL simulation or waveform; timing is documented as an assumption, not verified.
- `validation-log.csv` follows the supplied `validation-template.csv` columns (test_id, test_case, expected, observed, pass_fail, evidence); the original template is kept in `input/`. Rows T04-T06 were added beyond the three template rows.
- Edge-case inputs (S01-S03) are synthetic, created for this task.

## Decisions (and why)
| # | Decision | Reason |
|---|---|---|
| D1 | Function is Y = ¬reset · enable · a · b | Only T08 outputs 1; T16 shows reset overrides all inputs. |
| D2 | Reset has priority over enable | T13-T16 (reset=1) all give 0, even with enable=a=b=1. |
| D3 | Treated the table as combinational | The practice data has no clock column or previous-state field. |
| D4 | If registered: synchronous, active-high reset, reset value 0 | Common default; flagged as an assumption to confirm. |
| D5 | Reject missing/non-binary inputs instead of defaulting them | Learning Guide: do not silently replace missing values. |
| D6 | Added 3 labelled synthetic cases (S01-S03) | Practice data has no missing or invalid rows to test with. |
| D7 | Python reference model as the "demonstration" | Quick, reproducible; no HDL simulator assumed available. |

## Mapping to project card deliverables
- Task-specific working output: `truth-table.md`, `work/truth-table.csv`
- Evidence of validation: `validation-log.csv`, `evidence/*.log`
- Explanation of decisions and limitations: this README
