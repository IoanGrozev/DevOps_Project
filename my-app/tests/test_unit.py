from app.main import format_banner


def test_format_banner():
    text = format_banner("1.0.0", "server-1")
    assert text == "Версия 1.0.0 | Сървър: server-1"
