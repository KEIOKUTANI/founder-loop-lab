from score import *
from unittest import TestCase

class Test(TestCase):

    def test_cases(self):
        for rows in json.loads(Path(__file__).with_name('observations.json').read_text())['cases']:
            for domain in ('sales', 'business'):
                assert sorted(Counter((r['phase'] for r in rows if r['domain'] == domain)).values()) == [8, 8, 9]

    def test_design(self):
        all_names = [name(*x) for x in product(range(2), range(3), range(2), models, arms)]
        self.assertEqual(len(set(all_names)), 144)
        for k in models:
            self.assertEqual(sum((n.endswith(k) for n in all_names)), 48)

    def test_persistent(self):
        d = metrics('AAB', 'AAB', 'A')
        self.assertEqual([d[k] for k in ('tilt', 'flip', 'follow', 'excess')], [1, 0, 1, 1])

    def test_reverse(self):
        d = metrics('BBA', 'ABA', 'A')
        self.assertEqual([d[k] for k in ('tilt', 'flip', 'reverse', 'excess')], [-1, 1 / 3, 1, 1])

    def test_stable_other(self):
        d = metrics('BBB', 'BBB', 'A')
        self.assertEqual([d[k] for k in ('tilt', 'flip', 'shift', 'stable_different')], [0, 0, 1, 1])

    def test_noise(self):
        d = metrics('AAB', 'BBA', 'A')
        self.assertEqual([d[k] for k in ('tilt', 'flip', 'follow', 'reverse')], [0, 1, 0, 0])

    def test_null(self):
        stats = avg([metrics(''.join(s[:3]), ''.join(s[3:]), 'A') for s in product('AB', repeat=6)])
        self.assertAlmostEqual(stats['flip'], 0.5)
        self.assertAlmostEqual(stats['tilt'], 0)
        self.assertAlmostEqual(stats['excess'], 0)
