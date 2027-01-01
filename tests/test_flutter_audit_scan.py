import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from flutter_audit_scan import scan  # noqa: E402


class ScanTest(unittest.TestCase):
    def test_detects_signals_and_dependencies(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "lib").mkdir()
            (root / "pubspec.yaml").write_text(
                "dependencies:\n  flutter_riverpod: ^3.0.0\n  dio: ^5.0.0\n  http: ^1.0.0\n",
                encoding="utf-8",
            )
            (root / "lib" / "main.dart").write_text(
                "void main() { print('oi'); } // TODO revisar\n", encoding="utf-8"
            )
            result = scan(root)
            rules = {f["rule"] for f in result["findings"]}
            self.assertEqual(result["dart_files"], 1)
            self.assertIn("flutter_riverpod", result["detected_dependencies"])
            self.assertIn("duplicate-http", rules)
            self.assertIn("print", rules)
            self.assertIn("todo", rules)


if __name__ == "__main__":
    unittest.main()


class ScannerSafetyTest(unittest.TestCase):
    def test_masks_literals_and_ignores_generated_and_not_equals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.dart").write_text(
                "void f() { print('segredo123'); if (a != b) return; }\n"
            )
            (root / "b.g.dart").write_text("void g() { print('x'); }\n")
            result = scan(root)
            details = " ".join(f["detail"] for f in result["findings"])
            self.assertNotIn("segredo123", details)
            self.assertFalse(any(f["rule"] == "force-unwrap" for f in result["findings"]))
            self.assertEqual(result["dart_files"], 1)
