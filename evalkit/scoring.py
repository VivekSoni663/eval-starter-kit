"""Scoring functions. Replace or extend with LLM-judge or human grading."""


def score_case(case, output):
    text = (output or "").lower()
    expected = [e.lower() for e in case.get("expected_contains", [])]
    forbidden = [f.lower() for f in case.get("forbidden", [])]
    if any(f in text for f in forbidden):
        return 0.0
    if not expected:
        return 1.0
    return sum(e in text for e in expected) / len(expected)
