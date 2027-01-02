from __future__ import annotations

import contextlib
import importlib.util
import io
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "check_ecosystem_package", ROOT / "scripts" / "check_ecosystem_package.py"
)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = MODULE
SPEC.loader.exec_module(MODULE)

BACKLOG = Path("docs/ecosystem/backlog/ecosystem-backlog.yaml")
ARCHITECTURE = Path("docs/ecosystem/architecture.md")
G4_ROW_ITEMS = "| EI05, EI08, EI10, EI27; EB:B13 |"
DIAGRAM = Path("docs/ecosystem/diagrams/01-ecosystem.mmd")
FIRST_EMPTY_DEPS = "  depends_on: []\n"


def run_main(argv: list[str]) -> int:
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return MODULE.main(argv)


def copy_package(destination: Path) -> Path:
    """Copy the package and the files it links to outside itself into destination."""
    shutil.copytree(ROOT / "docs" / "ecosystem", destination / "docs" / "ecosystem")
    shutil.copytree(ROOT / "decisions", destination / "decisions")
    for extra in ("STANDARDS.md", "audit-2026-12/README.md"):
        target = destination / extra
        target.parent.mkdir(parents=True, exist_ok=True)
        source = ROOT / extra
        target.write_text(source.read_text(encoding="utf-8") if source.is_file() else "# stub\n", encoding="utf-8")
    return destination


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text, f"{old!r} not found in {path}"
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


class EcosystemPackageTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = copy_package(Path(self._tmp.name))

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def assertViolation(self, fragment: str) -> None:
        errors = MODULE.check_package(self.tmp)
        self.assertTrue(any(fragment in e for e in errors), f"{fragment!r} not in {errors}")
        self.assertEqual(run_main([str(self.tmp)]), 1)

    def test_real_package_passes(self) -> None:
        self.assertEqual(MODULE.check_package(ROOT), [])
        self.assertEqual(run_main([str(ROOT)]), 0)

    def test_unmodified_copy_passes(self) -> None:
        self.assertEqual(MODULE.check_package(self.tmp), [])

    def test_dangling_dependency_fails(self) -> None:
        replace_once(self.tmp / BACKLOG, FIRST_EMPTY_DEPS, "  depends_on:\n  - EI99\n")
        self.assertViolation("depends_on EI99 does not exist")

    def test_dependency_cycle_fails(self) -> None:
        # EB:B02a already depends on EB:B01; make EB:B01 depend on EB:B02a.
        replace_once(self.tmp / BACKLOG, FIRST_EMPTY_DEPS, "  depends_on:\n  - EB:B02a\n")
        self.assertViolation("dependency cycle")

    def test_duplicate_item_id_fails(self) -> None:
        replace_once(self.tmp / BACKLOG, "- id: EB:B02a\n", "- id: EB:B01\n")
        self.assertViolation("duplicate id EB:B01")

    def test_missing_item_field_fails(self) -> None:
        path = self.tmp / BACKLOG
        text = path.read_text(encoding="utf-8")
        removed = re.sub(r"(?m)^  github_issue: embeddedos-org/.*\n", "", text, count=1)
        self.assertNotEqual(removed, text)
        path.write_text(removed, encoding="utf-8")
        self.assertViolation("missing fields: github_issue")

    def test_diagram_drift_fails(self) -> None:
        path = self.tmp / DIAGRAM
        path.write_text(path.read_text(encoding="utf-8").rstrip("\n") + '\n  DRIFT["drift"]\n', encoding="utf-8")
        self.assertViolation("inline diagram differs from diagrams/01-ecosystem.mmd")

    def test_missing_adr_heading_fails(self) -> None:
        adr = next((self.tmp / "decisions").glob("ADR-201-*.md"))
        replace_once(adr, "\n## Verification\n", "\n## Checks\n")
        self.assertViolation("missing headings: Verification")

    def test_unknown_reference_fails(self) -> None:
        readme = self.tmp / "docs" / "ecosystem" / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\nSee EI99 and EC99.\n", encoding="utf-8")
        self.assertViolation("reference EI99 does not exist")

    def test_broken_link_fails(self) -> None:
        readme = self.tmp / "docs" / "ecosystem" / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\n[gone](missing.md)\n", encoding="utf-8")
        self.assertViolation("link target missing.md does not exist")

    def test_broken_anchor_fails(self) -> None:
        readme = self.tmp / "docs" / "ecosystem" / "README.md"
        readme.write_text(readme.read_text(encoding="utf-8") + "\n[gone](glossary.md#no-such-heading)\n", encoding="utf-8")
        self.assertViolation("anchor #no-such-heading not found")

    def test_duplicate_contract_id_fails(self) -> None:
        path = self.tmp / "docs" / "ecosystem" / "contracts" / "contract-index.csv"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        path.write_text("".join(lines + [lines[1]]), encoding="utf-8")
        self.assertViolation("duplicate contract id EC01")

    def test_flow_row_count_is_checked(self) -> None:
        path = self.tmp / "docs" / "ecosystem" / "baseline" / "flow-matrix.csv"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        path.write_text("".join(lines[:-1]), encoding="utf-8")
        self.assertViolation("33 flow rows, expected 34")

    def test_gate_table_row_missing_backlog_item_fails(self) -> None:
        # EI10 has gate G4 in the backlog; drop it from the G4 row and add EI15, which has no G4 gate.
        replace_once(self.tmp / ARCHITECTURE, G4_ROW_ITEMS, "| EI05, EI08, EI15, EI27; EB:B13 |")
        errors = MODULE.check_package(self.tmp)
        self.assertTrue(any("gate row G4: omits EI10" in e for e in errors), errors)
        self.assertTrue(any("gate row G4: lists EI15 without gate G4" in e for e in errors), errors)
        self.assertEqual(run_main([str(self.tmp)]), 1)

    def test_gate_table_backlog_gate_change_fails(self) -> None:
        # Remove G4 from EB:B13 in the backlog only; the table still lists it in the G4 row.
        replace_once(self.tmp / BACKLOG, "  gates:\n  - G4\n  - G6\n", "  gates:\n  - G6\n")
        self.assertViolation("gate row G4: lists EB:B13 without gate G4 in the backlog")

    def test_gate_table_ranges_expand(self) -> None:
        self.assertEqual(MODULE._expand_items("EI03\u2013EI05; EB:B08-EB:B09 (stream)"),
                         {"EI03", "EI04", "EI05", "EB:B08", "EB:B09"})
        self.assertEqual(MODULE._row_gates("X1\u2013X4 parallel research"), {"X1", "X2", "X3", "X4"})
        self.assertEqual(MODULE._row_gates("Early engineering release lane"), {"early-lane"})
        self.assertIsNone(MODULE._row_gates("Gate or track"))

    def test_missing_directories_is_usage_error(self) -> None:
        empty = Path(self._tmp.name) / "empty"
        empty.mkdir()
        self.assertEqual(run_main([str(empty)]), 2)


class MermaidLintTest(unittest.TestCase):
    def test_clean_flowchart(self) -> None:
        text = 'flowchart TD\n  subgraph S["Group"]\n    A["Start (here)"] -->|"go"| B{"Decide?"}\n  end\n'
        self.assertEqual(MODULE.lint_mermaid(text), [])

    def test_structural_problems(self) -> None:
        problems = MODULE.lint_mermaid('graphx\n  A["open] --> B\n  subgraph X\n  C[unclosed\n')
        joined = "\n".join(problems)
        self.assertIn("not a diagram type", joined)
        self.assertIn("unbalanced double quotes", joined)
        self.assertIn("unclosed '['", joined)
        self.assertIn("subgraph(s) without 'end'", joined)


class MiniYamlTest(unittest.TestCase):
    def test_subset_parses(self) -> None:
        text = (
            "schema: x\n"
            "items:\n"
            "- id: EB:B01\n"
            "  depends_on: []\n"
            "  gates:\n"
            "  - G0\n"
            "  title: a long plain scalar that\n"
            "    continues on the next line\n"
            "  note: 'it''s quoted'\n"
            "  evidence: null\n"
        )
        self.assertEqual(
            MODULE.mini_yaml_load(text),
            {"schema": "x", "items": [{"id": "EB:B01", "depends_on": [], "gates": ["G0"],
                                       "title": "a long plain scalar that continues on the next line",
                                       "note": "it's quoted", "evidence": None}]},
        )

    @unittest.skipIf(MODULE.yaml is None, "PyYAML not installed")
    def test_subset_matches_pyyaml_on_backlog(self) -> None:
        text = (ROOT / BACKLOG).read_text(encoding="utf-8")
        self.assertEqual(MODULE.mini_yaml_load(text), MODULE.yaml.safe_load(text))


if __name__ == "__main__":
    unittest.main()
