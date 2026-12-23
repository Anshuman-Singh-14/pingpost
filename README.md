# pingpost

One `send()` function with swappable notification channels. The first channel is a
Windows popup.

```python
from pingpost import Message, register, send
from pingpost.windows import WindowsPopup

register("windows", WindowsPopup("My App"))
send(Message(channel="windows", title="dbms lab", body="Starts at 4 pm"))
```

To see a real popup on Windows 10 or 11:

```
python -m pingpost "dbms lab" "Starts at 4 pm"
```

## Message format

`Message` is a typed [pydantic](https://docs.pydantic.dev) model.

| Field | Type | Meaning |
|---|---|---|
| `channel` | string | The name a channel was registered under, e.g. `windows` |
| `title` | string | Headline, required |
| `body` | string | Extra text, empty by default |
| `buttons` | list of strings | Button labels, none by default |

## Channels

A channel is anything you can call with a `Message`. It raises an error if it can't
deliver. Add your own with `register("name", channel)`.

`WindowsPopup` raises an error if:

- notifications are turned off in Windows settings
- the message has buttons, which it does not support yet

During Do Not Disturb, Windows accepts the popup but may put it straight in the
notification centre (Win+N). `WindowsPopup.is_muted()` tells you when that is on.

## Develop

Needs Python 3.12 or newer, in a virtual environment. The tests never show a popup.

```
python -m pip install -e ".[dev]"
python -m pytest
```

## Licence

MIT
