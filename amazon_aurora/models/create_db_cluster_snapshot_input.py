from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateDbClusterSnapshotInput(SdkBaseModel):
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class CreateDbClusterSnapshotInputDict(TypedDict):
    db_cluster_snapshot_identifier: str
    db_cluster_identifier: str
    tags: NotRequired[list[TagModelDict]]
