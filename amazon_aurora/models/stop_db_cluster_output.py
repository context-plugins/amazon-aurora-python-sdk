from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stop_db_cluster_result import StopDbClusterResult, StopDbClusterResultDict


class StopDbClusterOutput(SdkBaseModel):
    stop_db_cluster_result: Optional[StopDbClusterResult] = Field(default=UNSET, alias="StopDBClusterResult")


class StopDbClusterOutputDict(TypedDict):
    stop_db_cluster_result: NotRequired[StopDbClusterResultDict]
