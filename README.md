# pingpost

One `send()` function with swappable notification channels. The first channel
will be a Windows popup.

**Status:** skeleton. Only the message format exists; `send()` is not written yet.

## Message format

`Message` is a typed [pydantic](https://docs.pydantic.dev) model.

| Field | Type | Meaning |
|---|---|---|
| `channel` | string | Where to send it, e.g. `windows` |
| `title` | string | Headline, required |
| `body` | string | Extra text, empty by default |
| `buttons` | list of strings | Button labels, none by default |

## Develop

Needs Python 3.12 or newer, in a virtual environment.

```
python -m pip install -e ".[dev]"
python -m pytest
```

## Licence

MIT
