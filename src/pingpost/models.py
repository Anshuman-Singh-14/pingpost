from pydantic import BaseModel, Field


class Message(BaseModel):
    """One notification to deliver."""

    channel: str = Field(min_length=1)
    title: str = Field(min_length=1)
    body: str = ""
    buttons: list[str] = Field(default_factory=list)
