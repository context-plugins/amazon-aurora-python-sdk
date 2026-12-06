from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster import DbCluster, DbClusterDict


class DescribeDbClustersResult(SdkBaseModel):
    db_clusters: Optional[list[DbCluster]] = Field(default=UNSET, alias="DBClusters")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbClustersResultDict(TypedDict):
    db_clusters: NotRequired[list[DbClusterDict]]
    marker: NotRequired[str]
