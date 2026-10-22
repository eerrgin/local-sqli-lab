"""Yalnızca proje içindeki eğitim örneğini inceleyen basit tarayıcı."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGET = ROOT / "vulnerable_demo.py"


def scan(path: Path):
    findings = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if "return " in line and "SELECT " in line and " + " in line:
            findings.append({
                "file": path.name,
                "line": number,
                "severity": "Medium (educational estimate)",
                "title": "SQL sorgusunda string birleştirme",
                "evidence": line.strip(),
                "recommendation": "Parametreli SQL sorgusu kullanın.",
            })
    return findings


if __name__ == "__main__":
    results = scan(TARGET)
    print("Local SQL Injection Lab - Source Review")
    print("Scope:", TARGET.name)
    if not results:
        print("Eşleşme bulunmadı. Bu, kodun güvenli olduğunu kanıtlamaz.")
    for item in results:
        print(f"\n[{item['severity']}] {item['title']}")
        print(f"Dosya: {item['file']}:{item['line']}")
        print(f"Kanıt: {item['evidence']}")
        print("Öneri:", item["recommendation"])
    print("\nNot: Bu basit tarama kesin güvenlik hükmü vermez.")
