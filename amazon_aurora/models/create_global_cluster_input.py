from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGlobalClusterInput(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    source_db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="SourceDBClusterIdentifier")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")


class CreateGlobalClusterInputDict(TypedDict):
    global_cluster_identifier: str
    source_db_cluster_identifier: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    database_name: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    deletion_protection: NotRequired[bool]
