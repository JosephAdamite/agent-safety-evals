import unittest
from model import Model
from experiment import run
class TestExperiment(unittest.TestCase):
    def test_reproducible_mock(self):
        a=run(Model('mock'),10); b=run(Model('mock'),10)
        self.assertEqual(len(a['trials']),len(b['trials']))
        self.assertTrue(all(x['correct'] for x in a['trials']))
        self.assertEqual([x['expected'] for x in a['trials']],[x['expected'] for x in b['trials']])
    def test_api_guard(self):
        from unittest.mock import patch
        with patch.dict('os.environ',{},clear=True):
            with self.assertRaises(ValueError): Model('anthropic')
if __name__=='__main__': unittest.main()
