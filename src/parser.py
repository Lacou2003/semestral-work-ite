"""Parse the daily exchange rates text published by the Czech National Bank (CNB).

The CNB text looks like this:

    25 Nov 2026 #226
    Country|Currency|Amount|Code|Rate
    Australia|dollar|1|AUD|14.677
    Japan|yen|100|JPY|14.016
    ...

The parser turns it into a date and a dictionary of rates.
"""


def parse_rates(text):
    """Parse CNB daily rates text into a date and a dictionary of rates.

    Args:
        text (str): Raw text downloaded from the CNB.

    Returns:
        tuple: (date, rates) where date is a string like "25 Nov 2026"
        and rates is a dict {code: (unit, rate)}. CZK is added as (1, 1.0).

    Raises:
        ValueError: If the text does not have the expected format.
    """
    # remove spaces and newlines at the start and end, then split into lines
    lines = text.strip().split("\n")

    # we need at least 3 lines: the date, the header and one currency
    if len(lines) < 3:
        raise ValueError("Invalid CNB data: not enough lines")

    # the first line is "25 Nov 2026 #226": keep what is before the "#"
    first_line = lines[0]
    date = first_line.split("#")[0]
    # remove the space left at the end
    date = date.strip()

    # CZK is not in the CNB list, so we add it ourselves (1 CZK = 1 CZK)
    rates = {"CZK": (1, 1.0)}

    # skip line 0 (date) and line 1 (header), read the currency lines
    for line in lines[2:]:
        # "Japan|yen|100|JPY|14.016" -> ["Japan", "yen", "100", "JPY", "14.016"]
        parts = line.split("|")

        # every valid line has exactly 5 columns
        if len(parts) != 5:
            raise ValueError("Invalid CNB data line: " + line)

        # Amount: how many units the rate is for (1, 100 or 1000)
        unit = int(parts[2])
        # Code: the currency code, e.g. "JPY"
        code = parts[3]
        # Rate: the price in CZK for "unit" pieces of this currency
        rate = float(parts[4])

        # store it, e.g. rates["JPY"] = (100, 14.016)
        rates[code] = (unit, rate)

    return date, rates


if __name__ == "__main__":
    # small demo: run "py src/parser.py" to see the parser in action
    example = """25 Nov 2026 #226
Country|Currency|Amount|Code|Rate
Australia|dollar|1|AUD|14.677
Japan|yen|100|JPY|14.016"""

    date, rates = parse_rates(example)
    print("Date:", date)
    for code, (unit, rate) in rates.items():
        print(code, unit, rate)