import pytest
from pydantic import ValidationError

from pingpost import Message


def test_accepts_a_valid_message():
    message = Message(channel="windows", title="dbms lab", body="Starts at 4 pm")

    assert message.model_dump() == {
        "channel": "windows",
        "title": "dbms lab",
        "body": "Starts at 4 pm",
        "buttons": [],
    }


def test_rejects_a_message_without_a_title():
    with pytest.raises(ValidationError):
        Message(channel="windows", body="Starts at 4 pm")
