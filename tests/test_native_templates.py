"""The C templates produce complete, repeatable projects."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import new_project  # noqa: E402

TEMPLATES = ("c_library", "c_application")


def example_values(template):
    return json.loads((ROOT / "examples/values.json").read_text())[template]


def tree(root):
    return {p.relative_to(root).as_posix(): p.read_text() for p in root.rglob("*") if p.is_file()}


class NativeTemplateTests(unittest.TestCase):
    def test_examples_match_a_fresh_copy(self):
        for template in TEMPLATES:
            with self.subTest(template=template):
                files = new_project.render(template, example_values(template))
                example = ROOT / "examples" / template
                # Everything Git tracks or would add; ignored build output is not a difference.
                present = subprocess.run(
                    ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                    cwd=example, check=True, capture_output=True, text=True).stdout.split("\0")
                self.assertEqual({t for t in present if t and (example / t).is_file()}, set(files))
                for target, text in files.items():
                    self.assertEqual((example / target).read_text(), text, target)

    def test_two_copies_are_identical_and_complete(self):
        for template in TEMPLATES:
            with self.subTest(template=template), tempfile.TemporaryDirectory() as temporary:
                files = new_project.render(template, example_values(template))
                copies = [Path(temporary) / name for name in ("one", "two")]
                for copy in copies:
                    new_project.write(files, copy)
                self.assertEqual(tree(copies[0]), tree(copies[1]))
                self.assertEqual(tree(copies[0]), files)
                for target, text in files.items():
                    self.assertNotIn("{{", target + text.replace("${{", ""), target)

    def test_every_skeleton_file_is_in_the_catalogue(self):
        for template in TEMPLATES:
            base = ROOT / "templates" / template
            listed = {f["source"] for f in json.loads((base / "template.json").read_text())["files"]}
            present = {p.relative_to(ROOT).as_posix() for p in (base / "skeleton").rglob("*") if p.is_file()}
            self.assertEqual(present - listed, set())

    def test_source_archive_lists_every_project_file(self):
        generated_by_automake = {"Makefile.am", "configure.ac", ".gitignore"}
        for template in TEMPLATES:
            files = new_project.render(template, example_values(template))
            missing = {t for t in files if t not in generated_by_automake and t not in files["Makefile.am"]}
            self.assertEqual(missing, set(), template)

    def test_bad_values_are_refused(self):
        good = example_values("c_library")
        for change in ({"PROJECT_SLUG": "Bad-Slug"}, {"PROJECT_SLUG": "a\n"}, {"PROJECT_SLUG": "tests"}, {"PROJECT_NAME": 'x"y'},
                       {"PROJECT_DESCRIPTION": "two\nlines"}, {"VERSION": "1"}, {"GITHUB_OWNER": "a/b"},
                       {"PROJECT_NAME": ""}, {"UNKNOWN": "x"}):
            with self.subTest(change=change), self.assertRaises(new_project.TemplateError):
                new_project.render("c_library", {**good, **change})
        for name in ("missing", "../c_library", "adr"):
            with self.subTest(name=name), self.assertRaises(new_project.TemplateError):
                new_project.render(name, good)

    def test_existing_files_are_never_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            kept = Path(temporary) / "README.md"
            kept.write_text("mine")
            with self.assertRaises(new_project.TemplateError):
                new_project.write({"README.md": "new"}, Path(temporary))
            self.assertEqual(tree(Path(temporary)), {"README.md": "mine"})

    def run_main(self, destination, *settings):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = new_project.main(["c_library", str(destination), *(a for s in settings for a in ("--set", s))])
        return code, out.getvalue(), err.getvalue()

    def test_command_creates_a_project_or_writes_nothing(self):
        settings = [f"{name}={value}" for name, value in example_values("c_library").items()]
        with tempfile.TemporaryDirectory() as temporary:
            for bad in ("PROJECT_SLUG", settings[0]):
                with self.subTest(bad=bad):
                    code, out, err = self.run_main(Path(temporary) / "refused", *settings, bad)
                    self.assertEqual((code, out), (2, ""))
                    self.assertIn("expected each NAME=VALUE once", err)
                    self.assertFalse((Path(temporary) / "refused").exists())
            code, out, err = self.run_main(Path(temporary) / "made", *settings)
            self.assertEqual((code, err), (0, ""))
            self.assertIn(f"Created {len(tree(Path(temporary) / 'made'))} files", out)

    def test_manifest_scaffold_claims_nothing(self):
        text = (ROOT / "templates/repository_manifest/aes-manifest.yaml").read_text()
        self.assertIn("state: UNINITIALIZED", text)
        self.assertNotIn("certification", text)
        for template in TEMPLATES:
            native = (ROOT / "templates" / template / "skeleton/aes-manifest.yaml").read_text()
            shared = {line for line in text.splitlines() if not line.strip().startswith("#")}
            self.assertEqual(shared - set(native.splitlines()), set(), template)

    def test_examples_run_every_build_check(self):
        for template in TEMPLATES:
            workflow = (ROOT / f".github/workflows/aes-bld-001-{template.replace('_', '-')}.yml").read_text()
            self.assertIn(f"repository_subpath: examples/{template}", workflow)
            self.assertRegex(workflow, r"(?m)^\s+strict: true$")
            self.assertTrue(re.search(r"contents: read", workflow))


if __name__ == "__main__":
    unittest.main()
