from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbClusterSnapshotInput(SdkBaseModel):
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")


class DeleteDbClusterSnapshotInputDict(TypedDict):
    db_cluster_snapshot_identifier: str
