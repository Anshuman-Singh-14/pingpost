from pydantic import BaseModel, Field


class Button(BaseModel):
    label: str = Field(min_length=1)
    value: str = Field(min_length=1)  # what your program gets back when it is clicked


class Message(BaseModel):
    """One notification to deliver."""

    channel: str = Field(min_length=1)
    title: str = Field(min_length=1)
    body: str = ""
    buttons: list[Button] = Field(default_factory=list)
