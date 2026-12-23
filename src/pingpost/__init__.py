"""One send() function, many notification channels."""

from pingpost.core import Channel, register, send
from pingpost.models import Message

__all__ = ["Channel", "Message", "register", "send"]
