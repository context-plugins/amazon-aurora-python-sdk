from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine import EngineOrStr
from .tag_model import TagModel, TagModelDict


class CreateDbClusterInput(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    engine: EngineOrStr = Field(alias="Engine")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    enable_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnableCloudwatchLogsExports")


class CreateDbClusterInputDict(TypedDict):
    db_cluster_identifier: str
    engine: EngineOrStr
    engine_version: NotRequired[str]
    master_username: NotRequired[str]
    master_user_password: NotRequired[str]
    database_name: NotRequired[str]
    db_subnet_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    backup_retention_period: NotRequired[int]
    db_cluster_parameter_group_name: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    deletion_protection: NotRequired[bool]
    enable_cloudwatch_logs_exports: NotRequired[list[str]]
