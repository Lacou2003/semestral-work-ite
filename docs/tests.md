# Testing

## Approach

The program is split into independent modules, so each one is tested
separately with **unit tests** (`unittest`, built into Python).

| Module | Test file | Tests | How |
|---|---|---|---|
| `parser.py` | `tests/test_parser.py` | 6 | sample CNB text written by hand |
| `converter.py` | `tests/test_converter.py` | 6 | fixed rates dictionary |
| `fetcher.py` | `tests/test_fetcher.py` | 3 | network replaced by a **mock** |

Run all tests with one command:

```
python test_main.py
```

## Rationale

- **No internet in tests.** Real CNB rates change every day and the network
  can fail, so the tests use fixed data. The fetcher is tested with
  `unittest.mock.patch`, which replaces `requests.get` with a fake.
- **Expected values are calculated by hand**, not copied from the program output.
- **Both normal and error cases are tested**: every `ValueError` and
  `ConnectionError` raised by the code has a test.
- **Edge cases**: 100-unit currencies (JPY), zero amount, same currency,
  trailing newline in the CNB text.

## Sample inputs and outputs

### Parser

| Input | Expected output |
|---|---|
| First line `04 Nov 2026 #212` | date `"04 Nov 2026"` |
| Line `Australia\|dollar\|1\|AUD\|15.134` | `rates["AUD"] == (1, 15.134)` |
| Line `Japan\|yen\|100\|JPY\|15.812` | `rates["JPY"] == (100, 15.812)` |
| Any valid text | `rates["CZK"] == (1, 1.0)` |
| Text ending with a newline | parsed normally |
| Empty text | `ValueError` |
| Line without 5 columns | `ValueError` |

### Converter

Test rates: `EUR = (1, 24.335)`, `JPY = (100, 15.812)`.

| Input | Calculation | Expected output |
|---|---|---|
| 5000 JPY → CZK | 5000 × 15.812 ÷ 100 | `790.6` |
| 100 EUR → JPY | 100 × 24.335 = 2433.5 CZK, then 2433.5 × 100 ÷ 15.812 | `15390.21` |
| 100 EUR → EUR | same currency | `100` |
| -10 EUR → CZK | negative amount | `ValueError` |
| 0 EUR → CZK | zero amount | `ValueError` |
| 100 XYZ → CZK | unknown currency | `ValueError` |

### Fetcher (mocked)

| Simulated situation | Expected output |
|---|---|
| Server returns text | the same text |
| No connection | `ConnectionError` |
| Server error (e.g. 404) | `ConnectionError` |

## Manual tests of `main.py`

`main.py` only connects the tested modules, so it was checked by hand:

| Command | Output |
|---|---|
| `python main.py 100 EUR USD` | `100.00 EUR = ... USD (CNB rates from ...)` |
| `python main.py abc EUR USD` | `Error: invalid amount 'abc'` |
| `python main.py 100 XYZ USD` | `Error: Unknown currency: XYZ` |
| `python main.py 100` | `Usage: python main.py <amount> <from> <to>` |
| no internet | `Error: Could not reach the CNB...` |

## Known gaps

- `main.py` has no automated tests (only manual ones).
- The real CNB website is not tested automatically, because its data changes every day.