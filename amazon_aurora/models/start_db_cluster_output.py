from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .start_db_cluster_result import StartDbClusterResult, StartDbClusterResultDict


class StartDbClusterOutput(SdkBaseModel):
    start_db_cluster_result: Optional[StartDbClusterResult] = Field(default=UNSET, alias="StartDBClusterResult")


class StartDbClusterOutputDict(TypedDict):
    start_db_cluster_result: NotRequired[StartDbClusterResultDict]
