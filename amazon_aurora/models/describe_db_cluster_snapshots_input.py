from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeDbClusterSnapshotsInput(SdkBaseModel):
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    db_cluster_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotIdentifier")
    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    marker: Optional[str] = Field(default=UNSET, alias="Marker")


class DescribeDbClusterSnapshotsInputDict(TypedDict):
    db_cluster_identifier: NotRequired[str]
    db_cluster_snapshot_identifier: NotRequired[str]
    snapshot_type: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
