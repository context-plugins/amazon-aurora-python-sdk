from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_db_cluster_result import CreateDbClusterResult, CreateDbClusterResultDict


class CreateDbClusterOutput(SdkBaseModel):
    create_db_cluster_result: Optional[CreateDbClusterResult] = Field(default=UNSET, alias="CreateDBClusterResult")


class CreateDbClusterOutputDict(TypedDict):
    create_db_cluster_result: NotRequired[CreateDbClusterResultDict]
