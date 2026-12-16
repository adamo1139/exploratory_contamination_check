import unittest
from build_pruned import prune


class PruningTest(unittest.TestCase):
    def setUp(self):
        self.c = dict(
            allin=1,
            groups=[[8]],
            passages=[
                dict(pos=4, group=-1, text="noise"),
                dict(pos=8, group=0, text="ground truth"),
                dict(pos=10, group=-1, text="extra"),
            ],
        )
        self.label = dict(spans=[[1, 7, 12]])

    def test_remove_multiple_and_remap(self):
        action, (c, l) = prune(self.c, self.label, {0, 2})
        self.assertEqual(action, "edit")
        self.assertEqual(c["passages"], [self.c["passages"][1]])
        self.assertEqual(c["groups"], [[8]])
        self.assertEqual(l["spans"], [[0, 7, 12]])
        self.assertEqual(self.label["spans"], [[1, 7, 12]])

    def test_protect_evidence(self):
        self.assertEqual(prune(self.c, self.label, {1})[0], "keep")
        self.assertEqual(prune(self.c, dict(spans=[]), {1})[0], "support")
        self.assertEqual(prune(self.c, self.label, {-1, 0})[0], "question")
        self.assertEqual(prune(self.c, self.label, {0, 1, 2})[0], "empty")
        self.assertEqual(
            prune(dict(self.c, allin=float("nan")), self.label, {0})[0], "ambiguous"
        )

    def test_keep_spans_on_negative(self):
        self.assertEqual(prune(self.c, dict(spans=[[0, 0, 2]]), {0})[0], "keep")
