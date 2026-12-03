import pytest
from grades import compute_final_grade, remark


@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (80, 85, 90, 85.5),
        (70, 75, 80, 75.5),
        (90, 80, 70, 79.0),
    ],
)
def test_compute_final_grade_normal_values(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


def test_compute_final_grade_all_zero():
    assert compute_final_grade(0, 0, 0) == 0


def test_compute_final_grade_all_100():
    assert compute_final_grade(100, 100, 100) == 100


@pytest.mark.parametrize(
    "grade, expected",
    [
        (74.99, "FAILED"),
        (75, "PASSED"),
        (75.01, "PASSED"),
    ],
)
def test_remark_boundary(grade, expected):
    assert remark(grade) == expected


@pytest.mark.parametrize(
    "scores",
    [
        (-1, 50, 50),
        (101, 50, 50),
        (50, -1, 50),
        (50, 101, 50),
        (50, 50, -1),
        (50, 50, 101),
    ],
)
def test_compute_final_grade_invalid_scores(scores):
    with pytest.raises(ValueError, match="Scores must be 0-100"):
        compute_final_grade(*scores)
