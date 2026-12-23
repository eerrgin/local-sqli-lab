"""Build the local SQL-injection training lab from the checked-in templates."""

from __future__ import annotations

import shutil
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
PROJECT_NAME = "local-sqli-lab"
ARCHIVE_NAME = "local-sqli-lab.zip"


def build(output_dir: Path = HERE) -> tuple[Path, Path]:
    """Copy templates and create a deterministic archive in *output_dir*.

    The ZIP is assembled from the source templates, not from the output
    directory, so stale files left by an earlier build cannot leak into it.
    """
    templates = TEMPLATES
    if not templates.is_dir():
        raise FileNotFoundError(f"Template directory not found: {templates}")

    output_dir = Path(output_dir).expanduser().resolve()
    project_dir = output_dir / PROJECT_NAME
    archive_path = output_dir / ARCHIVE_NAME
    project_dir.mkdir(parents=True, exist_ok=True)

    sources = sorted(path for path in templates.rglob("*") if path.is_file())
    for source in sources:
        relative = source.relative_to(templates)
        target = project_dir / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)

    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for source in sources:
            relative = source.relative_to(templates)
            archive.write(source, (Path(PROJECT_NAME) / relative).as_posix())

    return project_dir, archive_path


def main() -> None:
    project_dir, archive_path = build()
    print("Project directory:", project_dir)
    print("ZIP archive:", archive_path)


if __name__ == "__main__":
    main()
