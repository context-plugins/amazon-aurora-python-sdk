from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_parameter_group import DbClusterParameterGroup, DbClusterParameterGroupDict


class DescribeDbClusterParameterGroupsResult(SdkBaseModel):
    db_cluster_parameter_groups: Optional[list[DbClusterParameterGroup]] = Field(
        default=UNSET, alias="DBClusterParameterGroups"
    )
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbClusterParameterGroupsResultDict(TypedDict):
    db_cluster_parameter_groups: NotRequired[list[DbClusterParameterGroupDict]]
    marker: NotRequired[str]
