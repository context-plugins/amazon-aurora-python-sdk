from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteGlobalClusterInput(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")


class DeleteGlobalClusterInputDict(TypedDict):
    global_cluster_identifier: str
