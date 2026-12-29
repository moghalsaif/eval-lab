"""A cheap code grader for numeric answers, to be checked against human labels before use."""
import re

NUMBER = re.compile(r"-?\d[\d,]*(?:\.\d+)?")


def numbers(text):
    return [float(m.replace(",", "")) for m in NUMBER.findall(str(text))]


def gold_number(gold):
    """The single number in a short gold answer, else None (not gradable by code)."""
    text = str(gold).strip()
    found = numbers(text)
    return found[0] if len(found) == 1 and len(text) <= 20 else None


def code_grade(gold, answer, tolerance=0.01):
    target = gold_number(gold)
    return any(abs(x - target) <= tolerance * abs(target) for x in numbers(answer))
