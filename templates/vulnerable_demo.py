"""Bilerek güvensiz eğitim örneği. Üretimde kullanmayın."""

def build_query(username: str) -> str:
    # LAB BULGUSU: Kullanıcı girdisi SQL metnine birleştiriliyor.
    return "SELECT id, username FROM users WHERE username = '" + username + "'"
