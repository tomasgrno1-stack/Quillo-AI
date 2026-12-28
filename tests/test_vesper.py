"""Spustenie z priecinka projektu: python -m unittest discover tests"""
import ast, ipaddress, os, pathlib, socket, sys, unittest, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]

WANT = {"_is_safe_public_url", "execute_python_sandbox", "friendly_error", "_MESSAGES"}
tree = ast.parse((ROOT / "app_public.py").read_text(encoding="utf-8"))
ns = dict(globals(), Tuple=__import__("typing").Tuple)
exec(compile(ast.Module([n for n in tree.body if getattr(n, "name", "") in WANT or (isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") in WANT)], []), "app", "exec"), ns)


class VesperTests(unittest.TestCase):
    def test_internal_urls_blocked(self):
        for url in ("http://127.0.0.1", "http://10.0.0.1", "http://169.254.169.254", "file:///etc/passwd"):
            self.assertFalse(ns["_is_safe_public_url"](url), url)

    def test_code_execution_off(self):
        os.environ.pop("VESPER_ALLOW_PY_EXEC", None)
        self.assertFalse(ns["execute_python_sandbox"]("print(1)")[0])

    def test_friendly_errors(self):
        self.assertIn("limit", ns["friendly_error"]("429 RESOURCE_EXHAUSTED"))
        self.assertIn("preťažený", ns["friendly_error"]("503 UNAVAILABLE"))


if __name__ == "__main__":
    unittest.main()
