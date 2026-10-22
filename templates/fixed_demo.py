"""Güvenli sorgu oluşturma örneği."""

def build_query(username: str):
    # SQL metni ve parametre değeri ayrı tutulur.
    return "SELECT id, username FROM users WHERE username = ?", (username,)
