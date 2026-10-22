# Local SQL Injection Lab

Eğitim amacıyla hazırlanmış, yalnızca yerel örnek dosyalarını kullanan laboratuvar.

## Gereksinimler
Python 3.10 veya üzeri. Harici paket gerekmez.

## Çalıştırma
```bash
python scanner.py
python -m unittest discover -s tests -v
```

## Kapsam ve güvenlik
Bu proje yalnızca kendi içindeki yapay Python örneğini tarar. Ağ bağlantısı kurmaz, uzak hedef taramaz ve gerçek kullanıcı verisi içermez. `vulnerable_demo.py` bilerek güvensiz eğitim örneğidir; üretimde kullanılmamalıdır.

## Sınırlamalar
`scanner.py` basit bir eğitim tarayıcısıdır; tam statik analiz aracı değildir. Yanlış pozitif ve yanlış negatif üretebilir.
