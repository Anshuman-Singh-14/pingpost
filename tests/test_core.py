import pytest

from pingpost import Message, core, register, send


@pytest.fixture(autouse=True)
def no_channels(monkeypatch):
    monkeypatch.setattr(core, "_channels", {})


def test_send_uses_the_channel_named_in_the_message():
    phone, desktop = [], []
    register("phone", phone.append)
    register("desktop", desktop.append)
    message = Message(channel="desktop", title="dbms lab")

    send(message)

    assert (phone, desktop) == ([], [message])


def test_unknown_channel_is_an_error():
    with pytest.raises(ValueError, match="unknown channel: 'pigeon'"):
        send(Message(channel="pigeon", title="dbms lab"))
