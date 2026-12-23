#!/usr/bin/env python3
"""Tests for vmodel_lint.py. Run with: python3 tools/test_vmodel_lint.py"""

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import vmodel_lint


def write(root, rel, content):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def run_cli(argv):
    buf = io.StringIO()
    with redirect_stdout(buf):
        code = vmodel_lint.main(argv)
    return code, buf.getvalue()


REQ = "`@id:REQ-001` `@upstream:external`\n# Feature: Login\n"
SYS = "`@id:SYS-001` `@upstream:REQ-001`\n# Feature: Auth system\n"
ADR = "`@id:ADR-001` `@upstream:SYS-001`\n# Feature: Auth detailed design\n"
ADR_PATH = "lib/chores/scheduler/adr/auth.feature.md"


class CheckTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        write(self.root, "docs/specs/login.feature.md", REQ)
        write(self.root, "docs/system-design/auth.feature.md", SYS)
        write(self.root, ADR_PATH, ADR)

    def tearDown(self):
        self._tmp.cleanup()

    def check(self, *extra):
        return run_cli(["check", "--root", str(self.root), *extra])

    def test_clean_chain_passes(self):
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("OK", out)

    def test_duplicate_id_fails(self):
        write(self.root, "docs/specs/dup.feature.md", REQ)
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("duplicate @id REQ-001", out)

    def test_missing_id_fails(self):
        write(self.root, "docs/specs/noid.feature.md", "`@upstream:external`\n# Feature: No id\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("missing @id", out)

    def test_malformed_id_fails(self):
        write(self.root, "docs/specs/bad.feature.md",
              "`@id:req1` `@upstream:external`\n# Feature: Bad\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("does not match PREFIX-NNN", out)

    def test_missing_upstream_on_lower_item_fails(self):
        write(self.root, "docs/system-design/orphan.feature.md",
              "`@id:SYS-002`\n# Feature: No upstream\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("SYS-002 has no @upstream link", out)

    def test_root_spec_requires_external(self):
        write(self.root, "docs/specs/root2.feature.md", "`@id:REQ-002`\n# Feature: Root\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("missing @upstream:external", out)

    def test_non_root_with_only_external_fails(self):
        write(self.root, "docs/system-design/ext.feature.md",
              "`@id:SYS-002` `@upstream:external`\n# Feature: Ext only\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("only links @upstream:external", out)

    def test_dangling_upstream_fails(self):
        write(self.root, "docs/system-design/dangling.feature.md",
              "`@id:SYS-002` `@upstream:REQ-999`\n# Feature: Dangling\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("dangling @upstream:REQ-999", out)

    def test_missing_downstream_warns_but_passes(self):
        (self.root / ADR_PATH).unlink()
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("WARN", out)
        self.assertIn("SYS-001 has no downstream", out)

    def test_strict_turns_downstream_warning_into_failure(self):
        (self.root / ADR_PATH).unlink()
        code, out = self.check("--strict")
        self.assertEqual(code, 1)

    def test_lowest_stage_needs_no_downstream(self):
        code, out = self.check()
        self.assertNotIn("ADR-001 has no downstream", out)
        self.assertEqual(code, 0)

    def test_prefix_location_mismatch_warns(self):
        write(self.root, "docs/specs/misplaced.feature.md",
              "`@id:SYS-002` `@upstream:REQ-001`\n# Feature: Misplaced\n")
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("does not match expected location", out)

    def test_adr_must_live_under_lib_adr(self):
        write(self.root, "docs/architecture/wrong.feature.md",
              "`@id:ADR-002` `@upstream:SYS-001`\n# Feature: Wrong place\n")
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("ADR-002", out)
        self.assertIn("does not match expected location", out)

    def test_missing_feature_header_fails(self):
        write(self.root, "docs/specs/prose.feature.md",
              "`@id:REQ-002` `@upstream:external`\nJust prose, no gherkin header.\n")
        code, out = self.check()
        self.assertEqual(code, 1)
        self.assertIn("missing `# Feature` header", out)

    def test_mdg_steps_and_scenario_headers_accepted(self):
        write(self.root, "docs/specs/mdg.feature.md",
              "`@id:REQ-002` `@upstream:external`\n# Feature: MDG file\n"
              "Some description.\n\n## Scenario: doing a thing\n"
              "* Given a thing\n* When I do it\n* Then it is done\n")
        code, out = self.check()
        self.assertEqual(code, 0)
        self.assertIn("OK", out)


class NextIdTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def next_id(self, prefix):
        return run_cli(["next-id", prefix, "--root", str(self.root)])

    def index(self):
        return json.loads((self.root / "tools" / "vmodel-index.json").read_text())

    def test_sequential_allocation_per_prefix(self):
        code, out = self.next_id("REQ")
        self.assertEqual((code, out.strip()), (0, "REQ-001"))
        _, out = self.next_id("REQ")
        self.assertEqual(out.strip(), "REQ-002")
        _, out = self.next_id("ADR")
        self.assertEqual(out.strip(), "ADR-001")
        index = self.index()
        self.assertEqual(index["counters"], {"REQ": 2, "ADR": 1})
        self.assertEqual(index["used"], ["REQ-001", "REQ-002", "ADR-001"])

    def test_skips_ids_already_used_in_feature_files(self):
        write(self.root, "docs/specs/login.feature.md", REQ)
        _, out = self.next_id("REQ")
        self.assertEqual(out.strip(), "REQ-002")

    def test_retired_ids_are_never_reissued(self):
        self.next_id("REQ")
        code, out = run_cli(["retire", "REQ-001", "--root", str(self.root)])
        self.assertEqual(code, 0)
        _, out = self.next_id("REQ")
        self.assertEqual(out.strip(), "REQ-002")
        self.assertIn("REQ-001", self.index()["retired"])

    def test_unknown_prefix_rejected(self):
        code, out = self.next_id("TST")
        self.assertEqual(code, 1)
        self.assertIn("unknown prefix", out)

    def test_retire_rejects_malformed_id(self):
        code, out = run_cli(["retire", "req1", "--root", str(self.root)])
        self.assertEqual(code, 1)
        self.assertIn("does not match PREFIX-NNN", out)


if __name__ == "__main__":
    unittest.main()
