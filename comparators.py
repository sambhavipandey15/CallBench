
from decimal import Decimal


def is_finite_number(value):
    return (
        type(value) in (int, float)
        and Decimal(str(value)).is_finite()
    )


def validate_rule(rule):
    if not isinstance(rule, dict):
        raise ValueError("Evaluation rule must be a dictionary")

    rule_type = rule.get("type")

    if rule_type not in (
        "exact_match",
        "case_insensitive",
        "numeric_tolerance"
    ):
        raise ValueError(
            f"Unsupported evaluation rule: {rule_type}"
        )

    if rule_type == "numeric_tolerance":
        if "tolerance" not in rule:
            raise ValueError("Numeric tolerance requires a tolerance value")

        tolerance = rule["tolerance"]

        if not is_finite_number(tolerance) or tolerance < 0:
            raise ValueError(
                "Tolerance must be a finite, non-negative number"
            )


def compare_values(expected, actual, rule=None):
    if rule is None:
        rule = {"type": "exact_match"}

    validate_rule(rule)

    rule_type = rule["type"]

    if rule_type == "exact_match":
        return expected == actual

    if rule_type == "case_insensitive":
        if not isinstance(expected, str) or not isinstance(actual, str):
            return False

        return expected.casefold() == actual.casefold()

    if rule_type == "numeric_tolerance":
        if not is_finite_number(expected):
            return False

        if not is_finite_number(actual):
            return False

        tolerance = Decimal(str(rule["tolerance"]))
        difference = abs(
            Decimal(str(expected)) - Decimal(str(actual))
        )

        return difference <= tolerance
