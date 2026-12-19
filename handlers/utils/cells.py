from itertools import product

SIMILAR_DIGITS = {
    "0": ("6", "8", "9"),
    "1": ("7",),
    "2": ("3", "5", "7"),
    "3": ("2", "5", "8"),
    "4": ("9",),
    "5": ("2", "3", "6", "8"),
    "6": ("0", "5", "8"),
    "7": ("1", "2"),
    "8": ("0", "3", "5", "6", "9"),
    "9": ("0", "4", "8"),
}


def get_similar_numbers(
    number: int | str,
    max_cell: int,
) -> set[str]:
    digits = str(number)
    variants = [(digit, *SIMILAR_DIGITS.get(digit, ())) for digit in digits]

    results = set()

    for combination in product(*variants):
        candidate = "".join(combination)

        for mask in product((True, False), repeat=len(candidate)):
            result = "".join(digit for digit, keep in zip(candidate, mask) if keep)

            if result and int(result) <= max_cell:
                results.add(result)

    results.discard(digits)

    return results
