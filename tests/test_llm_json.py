import pytest

from llm_json import parse_json_reply, text_of

ANSWER = '{"content": "Refunds take 5 days.", "raiseTicket": "not_required"}'


def test_plain_string():
    assert parse_json_reply(ANSWER)["raiseTicket"] == "not_required"


def test_list_of_blocks():
    blocks = [{"type": "text", "text": ANSWER}]
    assert parse_json_reply(blocks)["content"] == "Refunds take 5 days."


def test_fenced_json():
    fenced = "```json\n" + ANSWER + "\n```"
    assert parse_json_reply(fenced)["content"] == "Refunds take 5 days."


def test_text_of_ignores_non_text_blocks():
    blocks = [{"type": "thinking", "thinking": "hmm"}, {"type": "text", "text": "hi"}]
    assert text_of(blocks) == "hi"


def test_garbage_raises():
    with pytest.raises(ValueError):
        parse_json_reply("I cannot answer that")
