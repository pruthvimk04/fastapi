"""Pydantic schemas used by FastAPI example endpoints."""

from pydantic import BaseModel


class GreetingResponse(BaseModel):
    """Response model for the greeting endpoint.

    Attributes:
        message: The greeting message to return to the client.
    """

    message: str
