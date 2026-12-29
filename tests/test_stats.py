from evallab.graders import code_grade, gold_number
from evallab.stats import bootstrap_ci, kappa, mcnemar_p


def test_stats():
    assert bootstrap_ci([1] * 20) == (1.0, 1.0)
    assert mcnemar_p([1, 0], [1, 0]) == 1.0
    assert mcnemar_p([1] * 10, [0] * 10) < 0.01
    assert kappa([1, 0, 1, 0], [1, 0, 1, 0]) == 1.0
    assert abs(kappa([1, 1, 0, 0], [1, 0, 1, 0])) < 1e-9


def test_grader():
    assert gold_number("$1577.00") == 1577.0
    assert gold_number("Yes, it grew 3% in 2022") is None
    assert code_grade("$1,577", "Capex was 1,577 million")
    assert not code_grade("$1577", "Capex was 1,373 million")
