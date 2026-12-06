from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_db_instance_result import CreateDbInstanceResult, CreateDbInstanceResultDict


class CreateDbInstanceOutput(SdkBaseModel):
    create_db_instance_result: Optional[CreateDbInstanceResult] = Field(default=UNSET, alias="CreateDBInstanceResult")


class CreateDbInstanceOutputDict(TypedDict):
    create_db_instance_result: NotRequired[CreateDbInstanceResultDict]
