import subprocess
import sys
import unittest


class ImportOrderTests(unittest.TestCase):
    def test_public_runner_exports_in_a_fresh_interpreter(self):
        aggregator = "from promptlint.aggregators.base import Aggregator"
        core = "from promptlint.core import PromptResult, SuiteResult, SuiteRunner"
        for imports in ((aggregator, core), (core, aggregator)):
            with self.subTest(first=imports[0]):
                subprocess.run(
                    [sys.executable, "-c", "\n".join(imports)], check=True
                )
