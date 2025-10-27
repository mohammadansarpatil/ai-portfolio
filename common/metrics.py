def precision_at_k(y_true, y_scores, k=0.1):
    """
    Compute precision at top-k fraction.
    y_true: list/array of 0/1 labels
    y_scores: list/array of predicted probabilities
    k: fraction (0<k<=1), e.g., 0.1 means top 10%
    """
    if not (0 < k <= 1):
        raise ValueError("k must be in (0, 1].")
    n = max(1, int(len(y_scores) * k))
    order = sorted(range(len(y_scores)), key=lambda i: y_scores[i], reverse=True)
    top_idx = order[:n]
    positives = sum(y_true[i] for i in top_idx)
    return positives / n
