from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_db_instance_result import DeleteDbInstanceResult, DeleteDbInstanceResultDict


class DeleteDbInstanceOutput(SdkBaseModel):
    delete_db_instance_result: Optional[DeleteDbInstanceResult] = Field(default=UNSET, alias="DeleteDBInstanceResult")


class DeleteDbInstanceOutputDict(TypedDict):
    delete_db_instance_result: NotRequired[DeleteDbInstanceResultDict]
