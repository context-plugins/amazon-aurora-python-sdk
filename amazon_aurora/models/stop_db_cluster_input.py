from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StopDbClusterInput(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")


class StopDbClusterInputDict(TypedDict):
    db_cluster_identifier: str
