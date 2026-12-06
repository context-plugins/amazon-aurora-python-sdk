from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_instance import DbInstance, DbInstanceDict


class DescribeDbInstancesResult(SdkBaseModel):
    db_instances: Optional[list[DbInstance]] = Field(default=UNSET, alias="DBInstances")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbInstancesResultDict(TypedDict):
    db_instances: NotRequired[list[DbInstanceDict]]
    marker: NotRequired[str]
