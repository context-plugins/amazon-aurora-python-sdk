from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class RestoreDbClusterFromSnapshotInput(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    snapshot_identifier: str = Field(alias="SnapshotIdentifier")
    engine: str = Field(alias="Engine")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class RestoreDbClusterFromSnapshotInputDict(TypedDict):
    db_cluster_identifier: str
    snapshot_identifier: str
    engine: str
    engine_version: NotRequired[str]
    db_subnet_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
