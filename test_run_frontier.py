import itertools
import unittest

from run_frontier import edit_frontier


def runs(bits):
    return sum(b and (i == 0 or not bits[i-1]) for i, b in enumerate(bits))


def oracle(bits, weights):
    scores = [sum(weights)]*(runs(bits)+1)
    for edit in itertools.product(range(2), repeat=len(bits)):
        cost = sum(w for a, b, w in zip(bits, edit, weights) if a != b)
        for k in range(runs(edit), len(scores)):
            scores[k] = min(scores[k], cost)
    return tuple(scores)


class Cases(unittest.TestCase):
    def test_all_words(self):
        for n in range(9):
            for word in itertools.product((0, 1), repeat=n):
                for weights in ([1]*n, [(i*i+3*i+2) % 7 for i in range(n)]):
                    self.assertEqual(edit_frontier(word, weights), oracle(word, weights))

    def test_limits(self):
        for k in range(6):
            self.assertEqual(edit_frontier([1,0,1,1,0,1], limit=k), (4,2,1,0)[:k+1])

    def test_free_bridge(self):
        self.assertEqual(edit_frontier([1,0,1], [10,0,6]), (16,0,0))

    def test_long_span_iterator(self):
        self.assertEqual(edit_frontier((1 for _ in range(50000))), (50000,0))

    def test_big_integer(self):
        self.assertEqual(edit_frontier([1,0,1], [2**300,2**270,2**280]), (2**300+2**280,2**270,0))

    def test_invalid(self):
        for word, weights, limit in (([2], None, 0), ([1], [], 1), ([1], [-1], 1),
                                     ([1.0], None, 2), ([1], [1.0], 1), ([], None, -1)):
            with self.assertRaises(ValueError):
                edit_frontier(word, weights, limit)


if __name__ == '__main__':
    unittest.main()
