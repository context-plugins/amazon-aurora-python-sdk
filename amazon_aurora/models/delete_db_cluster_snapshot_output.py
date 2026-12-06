from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_db_cluster_snapshot_result import DeleteDbClusterSnapshotResult, DeleteDbClusterSnapshotResultDict


class DeleteDbClusterSnapshotOutput(SdkBaseModel):
    delete_db_cluster_snapshot_result: Optional[DeleteDbClusterSnapshotResult] = Field(
        default=UNSET, alias="DeleteDBClusterSnapshotResult"
    )


class DeleteDbClusterSnapshotOutputDict(TypedDict):
    delete_db_cluster_snapshot_result: NotRequired[DeleteDbClusterSnapshotResultDict]
