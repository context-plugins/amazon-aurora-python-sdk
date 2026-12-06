from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RebootDbClusterInput(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")


class RebootDbClusterInputDict(TypedDict):
    db_cluster_identifier: str
