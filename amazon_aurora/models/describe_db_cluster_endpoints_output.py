from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_db_cluster_endpoints_result import DescribeDbClusterEndpointsResult, DescribeDbClusterEndpointsResultDict


class DescribeDbClusterEndpointsOutput(SdkBaseModel):
    describe_db_cluster_endpoints_result: Optional[DescribeDbClusterEndpointsResult] = Field(
        default=UNSET, alias="DescribeDBClusterEndpointsResult"
    )


class DescribeDbClusterEndpointsOutputDict(TypedDict):
    describe_db_cluster_endpoints_result: NotRequired[DescribeDbClusterEndpointsResultDict]
