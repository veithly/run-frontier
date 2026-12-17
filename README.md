# run-frontier

Find the cheapest way to smooth a noisy binary signal at every allowed number of
active intervals. Each changed bit incurs its own nonnegative integer weight;
weights default to one. Python 3.10+, no dependencies.

    >>> from run_frontier import edit_frontier
    >>> edit_frontier([1, 1, 0, 1, 0, 1])
    (4, 2, 1, 0)
    >>> edit_frontier([1, 0, 1], [20, 3, 9], limit=1)
    (29, 3)
    >>> edit_frontier([])
    (0,)

The result at index j is the exact minimum cost to produce *at most* j one-runs,
not exactly j. The tuple ends at the original number of one-runs (later
budgets all have cost zero), or earlier if a smaller limit was set.

## Why compression is exact

Within a constant span of the input, an output of mixed bits can be replaced
by all copies of the input bit. This never increases cost or the number of
one-runs: replacing a mixed span by zeros deletes or shortens runs, and
replacing it by ones fills gaps or extends existing runs without adding a
new one. Thus some optimum is constant on each input span. Merge equal
neighbors, adding their weights. At each budget, track the cheapest score
ending in zero and in one. The only transition charging a run is zero to one.
Update budgets backwards to avoid mixing states between successive spans.

For n samples, s constant spans and k retained budgets this takes O(n + sk)
integer operations and O(n + k) storage, including the input copies, with only
O(k) rolling state. Test with `python -m unittest -q` and
`python -m doctest README.md`. MIT licensed.
