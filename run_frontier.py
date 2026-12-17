"""Minimum weighted edits to a binary signal at every run budget."""
from collections.abc import Iterable


def edit_frontier(signal: Iterable[int], weights: Iterable[int] | None = None,
                  limit: int | None = None) -> tuple[int, ...]:
    """Return costs at budgets 0 through min(limit, original one-runs).

    Item i is the minimum weighted Hamming distance to any word of the same
    length with *at most* i maximal one-runs. The last cost, if not truncated,
    is zero, so all larger budgets cost zero too.
    """
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError("limit must be a nonnegative integer or None")
    word = list(signal)
    if any(type(x) not in (int, bool) or x not in (0, 1) for x in word):
        raise ValueError("the signal must contain only binary digits")
    costs = [1] * len(word) if weights is None else list(weights)
    if len(costs) != len(word) or any(type(x) is not int or x < 0 for x in costs):
        raise ValueError("weights must be nonnegative integers, one per signal entry")
    spans: list[tuple[int, int]] = []
    for bit, weight in zip(word, costs):
        if spans and spans[-1][0] == bit:
            spans[-1] = (bit, spans[-1][1] + weight)
        else:
            spans.append((bit, weight))
    k = sum(bit for bit, _ in spans)
    if limit is not None:
        k = min(k, limit)
    inf = 1 + sum(costs)
    off = [0] * (k+1)
    on = [inf] * (k+1)
    for bit, weight in spans:
        zero = weight if bit else 0
        one = 0 if bit else weight
        for b in range(k, -1, -1):
            prev = off[b-1] if b else inf
            off[b], on[b] = min(off[b], on[b]) + zero, min(prev, on[b]) + one
    return tuple(min(a, b) for a, b in zip(off, on))
