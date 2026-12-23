"""Score the System Usability Scale (SUS) for the user test.

Source: Lewis, J. R. (2018). The System Usability Scale: Past, present, and future.
International Journal of Human-Computer Interaction. https://doi.org/10.1080/10447318.2018.1455307
The SUS itself: Brooke, J. (1996). SUS: A "quick and dirty" usability scale.
"""
from pathlib import Path

import pandas as pd

# The 10 standard SUS statements (Lewis 2018, Figure 1; item 8 with "awkward").
SUS_ITEMS = [
    "I think that I would like to use this system frequently.",
    "I found the system unnecessarily complex.",
    "I thought the system was easy to use.",
    "I think that I would need the support of a technical person to be able to use this system.",
    "I found the various functions in this system were well integrated.",
    "I thought there was too much inconsistency in this system.",
    "I would imagine that most people would learn to use this system very quickly.",
    "I found the system very awkward to use.",
    "I felt very confident using the system.",
    "I needed to learn a lot of things before I could get going with this system.",
]

# Sauro-Lewis curved grading scale (Lewis 2018, Table 1): lowest score for each grade.
GRADES = [
    (84.1, "A+"), (80.8, "A"), (78.9, "A-"), (77.2, "B+"), (74.1, "B"), (72.6, "B-"),
    (71.1, "C+"), (65.0, "C"), (62.7, "C-"), (51.7, "D"), (0.0, "F"),
]

AVERAGE_SUS = 68  # centre of the curved grading scale (grade C)


def sus_score(answers):
    """SUS score (0-100) from 10 answers on a 1-5 scale.

    Odd items: answer - 1. Even items: 5 - answer. Sum x 2.5.
    A missing answer (None) counts as 3, the centre of the scale.
    """
    if len(answers) != 10:
        raise ValueError("SUS needs exactly 10 answers")
    total = 0
    for i, a in enumerate(answers, start=1):
        a = 3 if a is None or pd.isna(a) else int(a)
        if not 1 <= a <= 5:
            raise ValueError(f"Answer {a} for item {i} is not between 1 and 5")
        total += (a - 1) if i % 2 == 1 else (5 - a)
    return total * 2.5


def sus_grade(score):
    """Letter grade for a SUS score (Sauro-Lewis curved grading scale)."""
    for lowest, grade in GRADES:
        if score >= lowest:
            return grade
    raise ValueError("SUS score must be between 0 and 100")


def _answer_number(value):
    """Google Forms may export '5 - Strongly agree'; keep only the number."""
    if value is None or pd.isna(value):
        return None
    return int(str(value).strip()[0])


def scores_from_form_csv(path):
    """Read the CSV export of the user test form and give one SUS score per person.

    The 10 SUS columns are found by their statement text, in the standard order.
    """
    df = pd.read_csv(Path(path))
    columns = []
    for item in SUS_ITEMS:
        key = item.rstrip(".").lower()
        match = [c for c in df.columns if key in c.lower()]
        if len(match) != 1:
            raise ValueError(f"Found {len(match)} columns for SUS item: {item}")
        columns.append(match[0])
    scores = df[columns].apply(
        lambda row: sus_score([_answer_number(v) for v in row]), axis=1
    )
    return pd.DataFrame({"SUS": scores, "Grade": scores.map(sus_grade)})


def summary(scores):
    """Mean, lowest and highest SUS score, and the grade of the mean."""
    s = scores["SUS"]
    mean = round(float(s.mean()), 1)
    return {
        "people": int(s.count()),
        "mean": mean,
        "lowest": float(s.min()),
        "highest": float(s.max()),
        "grade_of_mean": sus_grade(mean),
        "above_average": mean > AVERAGE_SUS,
    }
