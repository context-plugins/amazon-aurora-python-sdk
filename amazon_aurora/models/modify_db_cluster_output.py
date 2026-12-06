from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_db_cluster_result import ModifyDbClusterResult, ModifyDbClusterResultDict


class ModifyDbClusterOutput(SdkBaseModel):
    modify_db_cluster_result: Optional[ModifyDbClusterResult] = Field(default=UNSET, alias="ModifyDBClusterResult")


class ModifyDbClusterOutputDict(TypedDict):
    modify_db_cluster_result: NotRequired[ModifyDbClusterResultDict]
