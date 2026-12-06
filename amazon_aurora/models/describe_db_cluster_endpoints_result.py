from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_endpoint import DbClusterEndpoint, DbClusterEndpointDict


class DescribeDbClusterEndpointsResult(SdkBaseModel):
    db_cluster_endpoints: Optional[list[DbClusterEndpoint]] = Field(default=UNSET, alias="DBClusterEndpoints")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbClusterEndpointsResultDict(TypedDict):
    db_cluster_endpoints: NotRequired[list[DbClusterEndpointDict]]
    marker: NotRequired[str]
