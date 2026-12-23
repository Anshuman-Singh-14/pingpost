from collections.abc import Callable

from pingpost.models import Message

# A channel is anything you can call with a Message. It raises an error if it can't deliver.
Channel = Callable[[Message], None]

_channels: dict[str, Channel] = {}


def register(name: str, channel: Channel) -> None:
    """Set the channel used for this name, replacing any earlier one."""
    _channels[name] = channel


def send(message: Message) -> None:
    if message.channel not in _channels:
        raise ValueError(f"unknown channel: {message.channel!r}")
    _channels[message.channel](message)
