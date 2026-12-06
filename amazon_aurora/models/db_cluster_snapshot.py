from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DbClusterSnapshot(SdkBaseModel):
    db_cluster_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotIdentifier")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    snapshot_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SnapshotCreateTime")
    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    db_cluster_snapshot_arn: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotArn")


class DbClusterSnapshotDict(TypedDict):
    db_cluster_snapshot_identifier: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    snapshot_create_time: NotRequired[RFC3339DateTime]
    snapshot_type: NotRequired[str]
    allocated_storage: NotRequired[int]
    master_username: NotRequired[str]
    db_cluster_snapshot_arn: NotRequired[str]
