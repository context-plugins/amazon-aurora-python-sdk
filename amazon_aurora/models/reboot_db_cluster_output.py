from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reboot_db_cluster_result import RebootDbClusterResult, RebootDbClusterResultDict


class RebootDbClusterOutput(SdkBaseModel):
    reboot_db_cluster_result: Optional[RebootDbClusterResult] = Field(default=UNSET, alias="RebootDBClusterResult")


class RebootDbClusterOutputDict(TypedDict):
    reboot_db_cluster_result: NotRequired[RebootDbClusterResultDict]
