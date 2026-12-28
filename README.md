# Local SQL Injection Lab — proje üreticisi

**Proje sahibi ve geliştirici: Ergin Kaplan** · [GitHub @eerrgin](https://github.com/eerrgin) · [Kişisel profil](https://eerrgin.github.io/ergin-kaplan/)

Bu depo, yalnızca yerel ve yapay örneklerden oluşan bir SQL injection eğitim laboratuvarı ve ZIP paketi üretir. Gerçek site veya uzak hedef taramaz.

## Gereksinim
Python 3.10+; harici paket gerekmez.

## Kullanım

```bash
python build_lab_zip.py
```

Komut `local-sqli-lab/` klasörünü ve `local-sqli-lab.zip` dosyasını oluşturur. Üretilen laboratuvar içinde:

```bash
python scanner.py
python -m unittest discover -s tests -v
```

`local-sqli-lab.py`, eski komut adı korunması için `build_lab_zip.py` dosyasını çağıran uyumluluk başlatıcısıdır.
