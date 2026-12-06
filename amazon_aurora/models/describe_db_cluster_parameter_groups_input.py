from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeDbClusterParameterGroupsInput(SdkBaseModel):
    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbClusterParameterGroupsInputDict(TypedDict):
    db_cluster_parameter_group_name: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
