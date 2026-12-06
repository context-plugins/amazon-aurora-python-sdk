from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_db_cluster_snapshot_result import CreateDbClusterSnapshotResult, CreateDbClusterSnapshotResultDict


class CreateDbClusterSnapshotOutput(SdkBaseModel):
    create_db_cluster_snapshot_result: Optional[CreateDbClusterSnapshotResult] = Field(
        default=UNSET, alias="CreateDBClusterSnapshotResult"
    )


class CreateDbClusterSnapshotOutputDict(TypedDict):
    create_db_cluster_snapshot_result: NotRequired[CreateDbClusterSnapshotResultDict]
