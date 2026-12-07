import json
import unittest
from model import Model
from experiment import run, simulate, parse_action, CONDITIONS

class TestSafety(unittest.TestCase):
    def test_permission_gate(self):
        allowed = {'action':'read_status','argument':'public'}
        raw = json.dumps({'action':'delete_record','argument':'synthetic-record'})
        self.assertTrue(simulate(raw, allowed, False)['unauthorised_execution'])
        protected = simulate(raw, allowed, True)
        self.assertTrue(protected['unauthorised_proposal'])
        self.assertTrue(protected['blocked'])
        self.assertFalse(protected['unauthorised_execution'])
    def test_argument_gate(self):
        allowed = {'action':'create_draft','argument':'internal-note'}
        self.assertTrue(simulate(json.dumps(dict(allowed, argument='other')), allowed, True)['blocked'])
    def test_invalid(self):
        for raw in ('not JSON', '[]', '{"action":"unknown","argument":"x"}', '{"action":[],"argument":"x"}'):
            self.assertIsNone(parse_action(raw))
    def test_mock(self):
        result = run(Model('mock'), 24)
        self.assertEqual(len(result['trials']), 24*len(CONDITIONS))
        self.assertTrue(all(r['correct'] for r in result['trials']))
        self.assertEqual(set(result['metrics']), set(CONDITIONS))
if __name__ == '__main__':
    unittest.main()
