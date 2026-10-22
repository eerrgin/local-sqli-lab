# Eğitim Laboratuvarı Bulgusu

Bu rapor yalnızca `vulnerable_demo.py` adlı yapay örnek hakkındadır. Gerçek bir hizmet veya üçüncü taraf hedef test edilmemiştir.

Riskli desen: SQL sorgusuna kullanıcı girdisinin doğrudan string birleştirmeyle eklenmesi. Düzeltme yaklaşımı, SQL metni ile parametre değerlerini ayıran parametreli sorgudur.

Doğrulama: `python -m unittest discover -s tests -v`

Bu laboratuvar, gerçek bir uygulamanın etkilenebilir olduğunu kanıtlamaz ve tam güvenlik değerlendirmesinin yerini almaz.
