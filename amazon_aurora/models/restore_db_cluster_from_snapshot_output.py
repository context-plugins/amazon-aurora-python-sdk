from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .restore_db_cluster_from_snapshot_result import (
    RestoreDbClusterFromSnapshotResult,
    RestoreDbClusterFromSnapshotResultDict,
)


class RestoreDbClusterFromSnapshotOutput(SdkBaseModel):
    restore_db_cluster_from_snapshot_result: Optional[RestoreDbClusterFromSnapshotResult] = Field(
        default=UNSET, alias="RestoreDBClusterFromSnapshotResult"
    )


class RestoreDbClusterFromSnapshotOutputDict(TypedDict):
    restore_db_cluster_from_snapshot_result: NotRequired[RestoreDbClusterFromSnapshotResultDict]
