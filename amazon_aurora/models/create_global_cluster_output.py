from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_global_cluster_result import CreateGlobalClusterResult, CreateGlobalClusterResultDict


class CreateGlobalClusterOutput(SdkBaseModel):
    create_global_cluster_result: Optional[CreateGlobalClusterResult] = Field(
        default=UNSET, alias="CreateGlobalClusterResult"
    )


class CreateGlobalClusterOutputDict(TypedDict):
    create_global_cluster_result: NotRequired[CreateGlobalClusterResultDict]
