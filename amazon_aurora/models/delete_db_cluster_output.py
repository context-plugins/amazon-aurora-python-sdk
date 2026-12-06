from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_db_cluster_result import DeleteDbClusterResult, DeleteDbClusterResultDict


class DeleteDbClusterOutput(SdkBaseModel):
    delete_db_cluster_result: Optional[DeleteDbClusterResult] = Field(default=UNSET, alias="DeleteDBClusterResult")


class DeleteDbClusterOutputDict(TypedDict):
    delete_db_cluster_result: NotRequired[DeleteDbClusterResultDict]
