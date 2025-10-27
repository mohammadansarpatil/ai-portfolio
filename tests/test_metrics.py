from common.metrics import precision_at_k


def test_precision_at_k_basic():
    y_true = [1, 0, 1, 0, 1]
    y_scores = [0.9, 0.8, 0.2, 0.1, 0.05]
    # top 40% of 5 = top 2 items: indices with scores 0.9 and 0.8 => labels [1,0] => precision 0.5
    assert abs(precision_at_k(y_true, y_scores, k=0.4) - 0.5) < 1e-9
