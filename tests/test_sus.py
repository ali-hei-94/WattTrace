"""Tests for the SUS scoring and the right answers of the user test tasks."""
import pandas as pd
import pytest

from ghgtool.results import results_table
from ghgtool.sus import (
    SUS_ITEMS, scores_from_form_csv, summary, sus_grade, sus_score,
)


def test_best_and_worst_answers():
    best = [5, 1] * 5  # agree with good items, disagree with bad items
    worst = [1, 5] * 5
    assert sus_score(best) == 100
    assert sus_score(worst) == 0


def test_all_neutral_answers_give_50():
    assert sus_score([3] * 10) == 50


def test_missing_answer_counts_as_3():
    assert sus_score([None] + [3] * 9) == 50


def test_example_score():
    # odd: (4-1)*5 = 15, even: (5-2)*5 = 15 -> 30 * 2.5 = 75
    assert sus_score([4, 2] * 5) == 75


@pytest.mark.parametrize("bad", [[3] * 9, [3] * 9 + [6], [0] + [3] * 9])
def test_wrong_answers_are_refused(bad):
    with pytest.raises(ValueError):
        sus_score(bad)


@pytest.mark.parametrize("score, grade", [
    (100, "A+"), (84.1, "A+"), (82.5, "A"), (80.0, "A-"), (68, "C"),
    (65.0, "C"), (64.9, "C-"), (55, "D"), (51.6, "F"), (0, "F"),
])
def test_grades(score, grade):
    assert sus_grade(score) == grade


def test_grade_refuses_negative_score():
    with pytest.raises(ValueError):
        sus_grade(-1)


def test_scores_from_google_form_csv(tmp_path):
    # Google Forms grid export: "Question [statement]" columns, answers like "4"
    cols = {f"How much do you agree? [{item}]": None for item in SUS_ITEMS}
    rows = [
        [5, 1] * 5,          # 100
        ["4", "2"] * 5,      # 75
        [3] * 10,            # 50
    ]
    df = pd.DataFrame(rows, columns=list(cols))
    df.insert(0, "Timestamp", ["t1", "t2", "t3"])
    path = tmp_path / "answers.csv"
    df.to_csv(path, index=False)

    scores = scores_from_form_csv(path)
    assert list(scores["SUS"]) == [100, 75, 50]
    assert list(scores["Grade"]) == ["A+", "B", "F"]

    s = summary(scores)
    assert s == {"people": 3, "mean": 75.0, "lowest": 50.0, "highest": 100.0,
                 "grade_of_mean": "B", "above_average": True}


def test_answers_with_labels_are_read(tmp_path):
    df = pd.DataFrame([["5 - Strongly agree", "1 - Strongly disagree"] * 5],
                      columns=[f"Q [{item}]" for item in SUS_ITEMS])
    path = tmp_path / "a.csv"
    df.to_csv(path, index=False)
    assert list(scores_from_form_csv(path)["SUS"]) == [100]


def test_missing_sus_column_is_reported(tmp_path):
    path = tmp_path / "a.csv"
    pd.DataFrame({"Timestamp": ["t1"]}).to_csv(path, index=False)
    with pytest.raises(ValueError):
        scores_from_form_csv(path)


# The right answers of the three tasks in docs/user_test_plan.md
def _row(state, ai_share=0.15, mwh=None):
    t = results_table(state, ai_share, mwh)
    return t[t["Method"].str.startswith("State")].iloc[0]


def test_task_1_texas_total():
    assert round(_row("Texas")["Total (Mt CO2e)"], 2) == 7.63


def test_task_2_virginia_ai_part_at_20_percent():
    assert round(_row("Virginia", 0.20)["AI part (Mt CO2e)"], 2) == 1.66


def test_task_3_own_electricity_number():
    assert round(_row("Virginia", mwh=10_000_000)["Total (Mt CO2e)"], 2) == 2.45
