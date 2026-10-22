"""templates/ içeriğini laboratuvar klasörüne ve ZIP paketine dönüştürür."""
from pathlib import Path
import shutil
import zipfile

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
PROJECT = Path("local-sqli-lab")


def main():
    if not TEMPLATES.is_dir():
        raise FileNotFoundError(f"Şablon klasörü bulunamadı: {TEMPLATES}")
    PROJECT.mkdir(parents=True, exist_ok=True)
    for source in TEMPLATES.rglob("*"):
        if source.is_file():
            target = PROJECT / source.relative_to(TEMPLATES)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    archive = Path("local-sqli-lab.zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in PROJECT.rglob("*"):
            if path.is_file():
                zf.write(path, path.as_posix())
    print("Proje klasörü:", PROJECT.resolve())
    print("ZIP dosyası:", archive.resolve())


if __name__ == "__main__":
    main()
