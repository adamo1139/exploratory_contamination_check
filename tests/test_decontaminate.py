import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import decontaminate as dc


class TestScreen(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.path=self.root/'progress.jsonl'
        train=[['unrelated', [['a',1,'x',1]]],
               ['same', [['a',2,'x',2],['b',1,'y',3]]]]
        queries=[['de','q0','A'],['en','q0','A'],['en','q1','B']]
        (self.root/'questions.json').write_text(json.dumps([train,queries]))
        np.savez(self.root/'bge_top20.npz',ids=np.array([[0,1]]*3),scores=np.array([[.9,.7]]*3))
        self.data=dc.load(self.root,'bge',2)
        self.tasks=list(dc.pairs(*self.data[:3],'knowledge'))

    def test_partial_and_resume(self):
        self.assertEqual(len(self.tasks),4)
        self.assertEqual(json.loads(self.tasks[0][1]['messages'][1]['content']),['A','unrelated'])
        self.assertNotEqual(self.tasks[0][0],next(dc.pairs(*self.data[:3],'factual'))[0])
        done={}
        with patch.object(dc,'completion',side_effect=[
                ({'same':False},{'model':dc.MODEL}),({'same':True},{'model':dc.MODEL})]):
            dc.judge(iter(self.tasks[:2]),self.path,done,1,'mock')
        with self.path.open('a') as f:
            f.write('{"uid":')
        self.assertEqual(dc.load_progress(self.path),done)
        counts=dc.export(self.root,*self.data,'knowledge',done)
        self.assertEqual((counts['matched_queries'],counts['pending_queries'],counts['flagged_rows']),(2,1,2))
        with patch.object(dc,'completion',return_value=({'same':False},{'model':dc.MODEL})):
            dc.judge(iter(self.tasks[2:]),self.path,done,2,'mock')
        self.assertEqual(dc.load_progress(self.path),done)
        counts=dc.export(self.root,*self.data,'knowledge',done)
        self.assertEqual((counts['negative_queries'],counts['judged_pairs']),(1,6))

    def test_error_stays_pending(self):
        with patch.object(dc,'completion',return_value=({'same':'False'},{'model':dc.MODEL})):
            with self.assertRaises(RuntimeError):
                dc.judge(iter(self.tasks),self.path,{},1,'mock')
        self.assertEqual(dc.load_progress(self.path),{})
        with self.assertRaises(ValueError):
            dc.load(self.root,'bge',3)


    def test_translation_recall(self):
        from embed_questions import metrics
        predictions = np.array([[0, 8, 7, 6, 9, 5], [8, 1, 3, 5, 6, 7], [5, 8, 9, 1, 7, 2]])
        self.assertEqual(metrics(predictions), [1/3, 2/3, 1.0])


if __name__=='__main__':
    unittest.main()
