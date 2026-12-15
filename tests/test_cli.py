"""Lightweight tests that need no torch / model downloads.

These guard the first-run experience: importing the package, asking the
CLI for help/version, and every shipped module at least compiling.
Run with: python -m unittest tests.test_cli -v
"""

import compileall
import io
import pathlib
import unittest
from contextlib import redirect_stderr, redirect_stdout

import llmforge
from llmforge import cli


class TestPackageImport(unittest.TestCase):
    def test_version_is_exposed_without_heavy_deps(self):
        self.assertTrue(llmforge.__version__)
        self.assertIn("InferenceEngine", dir(llmforge))

    def test_unknown_attribute_raises(self):
        with self.assertRaises(AttributeError):
            llmforge.does_not_exist  # noqa: B018


class TestCLI(unittest.TestCase):
    def run_cli(self, argv):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = cli.main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_help(self):
        code, out, _ = self.run_cli(["--help"])
        self.assertEqual(code, 0)
        self.assertIn("generate", out)
        self.assertIn("chat", out)

    def test_version_matches_package(self):
        code, out, _ = self.run_cli(["--version"])
        self.assertEqual(code, 0)
        self.assertEqual(out.strip(), llmforge.__version__)

    def test_no_args_is_usage_error_not_traceback(self):
        code, _, err = self.run_cli([])
        self.assertEqual(code, 2)
        self.assertIn("usage:", err)

    def test_unknown_subcommand_is_usage_error(self):
        code, _, err = self.run_cli(["frobnicate"])
        self.assertEqual(code, 2)
        self.assertIn("unknown subcommand", err)


class TestAllModulesCompile(unittest.TestCase):
    def test_package_compiles(self):
        pkg = pathlib.Path(llmforge.__file__).parent
        # quiet=2 suppresses output; returns False if any file fails
        # (this is what caught the server.py syntax error).
        self.assertTrue(compileall.compile_dir(str(pkg), quiet=2))


if __name__ == "__main__":
    unittest.main()
