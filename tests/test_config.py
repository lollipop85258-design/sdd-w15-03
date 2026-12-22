import config


def test_config_values():
    assert config.MODEL == "openai/gpt-oss-20b"
    assert config.MAX_INPUT_CHARS == 1000
    assert config.CARD_COUNT == 3
    assert "基礎" in config.LEVELS
    assert "進階" in config.LEVELS