import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('review_vars',p/'scripts/review_vars.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class ReviewTests(unittest.TestCase):
    def test_good(self):
        self.assertEqual(m.review('variable "region" {\n type = string\n description = "AWS region"\n}'),[])
    def test_sensitive(self):
        r=m.review('variable "api_token" {\n type = string\n}')
        self.assertIn(('api_token','T002'),r)
        self.assertIn(('api_token','T001'),r)
    def test_type(self):
        self.assertIn(('region','T003'),m.review('variable "region" {\n description = "Where"\n}'))
    def test_fixture(self):
        self.assertEqual(len(m.review((p/'fixtures/variables.tf').read_text())),2)
    def test_invalid(self):
        with self.assertRaises(ValueError):m.review('variable "region" {')
if __name__=='__main__':unittest.main()
