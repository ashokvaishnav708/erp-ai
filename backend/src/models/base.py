from typing import Annotated

from pydantic import BaseModel, BeforeValidator, ConfigDict

OptionalStr = Annotated[str | None, BeforeValidator(lambda v: v or None)]


class Base(BaseModel):
    model_config = ConfigDict(frozen=True)
