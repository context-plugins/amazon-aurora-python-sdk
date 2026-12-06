from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_global_cluster_result import DeleteGlobalClusterResult, DeleteGlobalClusterResultDict


class DeleteGlobalClusterOutput(SdkBaseModel):
    delete_global_cluster_result: Optional[DeleteGlobalClusterResult] = Field(
        default=UNSET, alias="DeleteGlobalClusterResult"
    )


class DeleteGlobalClusterOutputDict(TypedDict):
    delete_global_cluster_result: NotRequired[DeleteGlobalClusterResultDict]
