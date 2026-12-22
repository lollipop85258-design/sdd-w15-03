import pytest
import ai_client
import service


def test_make_cards_blank_notes():
    ask = ai_client.make_fake_ask("Q: 測試\nA: 答案")
    result = service.make_cards("   ", "基礎", ask)
    assert result["ok"] is False
    assert result["message"] == "請先貼上筆記內容。"


def test_make_cards_too_long():
    ask = ai_client.make_fake_ask("Q: 測試\nA: 答案")
    result = service.make_cards("字" * 1001, "基礎", ask)
    assert result["ok"] is False
    assert result["message"] == "筆記太長，請在 1000 字以內。"


def test_make_cards_invalid_level():
    ask = ai_client.make_fake_ask("Q: 測試\nA: 答案")
    result = service.make_cards("這是一段筆記", "專家", ask)
    assert result["ok"] is False
    assert result["message"] == "請選擇難度。"


def test_make_cards_ai_error():
    def failing_ask(prompt):
        raise RuntimeError("network error")

    result = service.make_cards("這是一段筆記", "基礎", failing_ask)
    assert result["ok"] is False
    assert result["message"] == "AI 暫時無法回應，請稍後再試。"


def test_make_cards_bad_format():
    ask = ai_client.make_fake_ask("這是一段沒有 Q 和 A 的回覆")
    result = service.make_cards("這是一段筆記", "基礎", ask)
    assert result["ok"] is False
    assert result["message"] == "AI 回覆格式不正確，請再試一次。"


def test_make_cards_success():
    fake_reply = (
        "Q: 什麼是 CI？\n"
        "A: 持續整合。\n\n"
        "Q: 什麼是 CD？\n"
        "A: 持續部署。\n\n"
        "Q: 什麼是 pytest？\n"
        "A: Python 測試框架。"
    )
    ask = ai_client.make_fake_ask(fake_reply)
    result = service.make_cards("CI/CD 與測試筆記", "進階", ask)
    assert result["ok"] is True
    assert result["message"] == "已產生 3 張卡片。"
    assert len(result["cards"]) == 3