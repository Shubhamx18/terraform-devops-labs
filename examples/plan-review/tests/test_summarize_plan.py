"""Unit tests for Terraform plan-review summaries."""
import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "summarize-plan.py"
spec = importlib.util.spec_from_file_location("terraform_plan_summary", SCRIPT)
summary = importlib.util.module_from_spec(spec)
spec.loader.exec_module(summary)


class PlanReviewTests(unittest.TestCase):
    def test_no_resources(self):
        self.assertEqual(summary.summarize({"resource_changes": []}), [])

    def test_create_and_update(self):
        result = summary.summarize({"resource_changes": [
            {"address": "b", "change": {"actions": ["update"]}},
            {"address": "a", "change": {"actions": ["create"]}}
        ]})
        self.assertIn(("a", "create"), result)
        self.assertIn(("b", "update"), result)

    def test_replace_order_independent(self):
        self.assertEqual(summary.classify(["delete", "create"]), "replace")
        self.assertEqual(summary.classify(["create", "delete"]), "replace")

    def test_no_attribute_values_disclosed(self):
        data = {"resource_changes": [{"address": "aws_db_instance.db", "change": {
            "actions": ["update"], "after": {"password": "sensitive-fixture-value"}}}]}
        result = repr(summary.summarize(data))
        self.assertNotIn("sensitive-fixture-value", result)


if __name__ == "__main__":
    unittest.main()
