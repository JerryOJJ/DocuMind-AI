from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints


class AskRequest(BaseModel):
    question: Annotated[str, StringConstraints(strip_whitespace=True)] = Field(
        min_length=1
    )
    document_id: Annotated[str, StringConstraints(strip_whitespace=True)] = Field(
        min_length=1
    )
