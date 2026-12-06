from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_db_cluster_snapshots_result import DescribeDbClusterSnapshotsResult, DescribeDbClusterSnapshotsResultDict


class DescribeDbClusterSnapshotsOutput(SdkBaseModel):
    describe_db_cluster_snapshots_result: Optional[DescribeDbClusterSnapshotsResult] = Field(
        default=UNSET, alias="DescribeDBClusterSnapshotsResult"
    )


class DescribeDbClusterSnapshotsOutputDict(TypedDict):
    describe_db_cluster_snapshots_result: NotRequired[DescribeDbClusterSnapshotsResultDict]
