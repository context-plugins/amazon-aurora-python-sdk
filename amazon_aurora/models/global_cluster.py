from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .global_cluster_member import GlobalClusterMember, GlobalClusterMemberDict


class GlobalCluster(SdkBaseModel):
    global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="GlobalClusterIdentifier")
    global_cluster_arn: Optional[str] = Field(default=UNSET, alias="GlobalClusterArn")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    global_cluster_members: Optional[list[GlobalClusterMember]] = Field(default=UNSET, alias="GlobalClusterMembers")


class GlobalClusterDict(TypedDict):
    global_cluster_identifier: NotRequired[str]
    global_cluster_arn: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    database_name: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    deletion_protection: NotRequired[bool]
    global_cluster_members: NotRequired[list[GlobalClusterMemberDict]]
