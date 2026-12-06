from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    values: Optional[list[str]] = Field(default=UNSET, alias="Values")


class FilterDict(TypedDict):
    name: NotRequired[str]
    values: NotRequired[list[str]]
