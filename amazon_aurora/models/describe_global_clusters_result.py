from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_cluster import GlobalCluster, GlobalClusterDict


class DescribeGlobalClustersResult(SdkBaseModel):
    global_clusters: Optional[list[GlobalCluster]] = Field(default=UNSET, alias="GlobalClusters")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeGlobalClustersResultDict(TypedDict):
    global_clusters: NotRequired[list[GlobalClusterDict]]
    marker: NotRequired[str]
