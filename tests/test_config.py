from app.core.config import Settings


def test_settings_from_env(monkeypatch) -> None:
    monkeypatch.setenv("PROJECT_NAME", "Test API")
    monkeypatch.setenv("DEBUG", "true")
    monkeypatch.setenv("CORS_ORIGINS", '["http://example.com"]')

    settings = Settings(_env_file=None)

    assert settings.PROJECT_NAME == "Test API"
    assert settings.DEBUG is True
    assert settings.CORS_ORIGINS == ["http://example.com"]
