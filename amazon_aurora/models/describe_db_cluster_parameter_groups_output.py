from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_db_cluster_parameter_groups_result import (
    DescribeDbClusterParameterGroupsResult,
    DescribeDbClusterParameterGroupsResultDict,
)


class DescribeDbClusterParameterGroupsOutput(SdkBaseModel):
    describe_db_cluster_parameter_groups_result: Optional[DescribeDbClusterParameterGroupsResult] = Field(
        default=UNSET, alias="DescribeDBClusterParameterGroupsResult"
    )


class DescribeDbClusterParameterGroupsOutputDict(TypedDict):
    describe_db_cluster_parameter_groups_result: NotRequired[DescribeDbClusterParameterGroupsResultDict]
