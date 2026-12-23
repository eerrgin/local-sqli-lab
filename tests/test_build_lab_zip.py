"""Regression tests for the local lab builder."""

from __future__ import annotations

import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

import build_lab_zip


class BuildLabZipTests(unittest.TestCase):
    def test_build_copies_templates_and_creates_archive(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            project, archive = build_lab_zip.build(output)

            self.assertTrue(project.is_dir())
            self.assertTrue(archive.is_file())
            expected = {
                path.relative_to(build_lab_zip.TEMPLATES).as_posix()
                for path in build_lab_zip.TEMPLATES.rglob("*")
                if path.is_file()
            }
            copied = {
                path.relative_to(project).as_posix()
                for path in project.rglob("*")
                if path.is_file()
            }
            self.assertEqual(copied, expected)

            with zipfile.ZipFile(archive) as bundle:
                archived = {
                    name.removeprefix(f"{build_lab_zip.PROJECT_NAME}/")
                    for name in bundle.namelist()
                }
            self.assertEqual(archived, expected)

    def test_archive_does_not_include_stale_output_files(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp)
            project = output / build_lab_zip.PROJECT_NAME
            project.mkdir()
            (project / "stale.txt").write_text("old output", encoding="utf-8")

            _, archive = build_lab_zip.build(output)

            with zipfile.ZipFile(archive) as bundle:
                self.assertNotIn(
                    f"{build_lab_zip.PROJECT_NAME}/stale.txt", bundle.namelist()
                )

    def test_output_directory_is_independent_of_current_working_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "build-output"
            project, archive = build_lab_zip.build(output)
            self.assertEqual(project.parent, output.resolve())
            self.assertEqual(archive.parent, output.resolve())


if __name__ == "__main__":
    unittest.main()
