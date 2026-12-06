from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot import DbClusterSnapshot, DbClusterSnapshotDict


class DescribeDbClusterSnapshotsResult(SdkBaseModel):
    db_cluster_snapshots: Optional[list[DbClusterSnapshot]] = Field(default=UNSET, alias="DBClusterSnapshots")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbClusterSnapshotsResultDict(TypedDict):
    db_cluster_snapshots: NotRequired[list[DbClusterSnapshotDict]]
    marker: NotRequired[str]
