from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyDbClusterInput(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    new_db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="NewDBClusterIdentifier")
    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    vpc_security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="VpcSecurityGroupIds")
    apply_immediately: Optional[bool] = Field(default=UNSET, alias="ApplyImmediately")
    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")


class ModifyDbClusterInputDict(TypedDict):
    db_cluster_identifier: str
    new_db_cluster_identifier: NotRequired[str]
    backup_retention_period: NotRequired[int]
    db_cluster_parameter_group_name: NotRequired[str]
    vpc_security_group_ids: NotRequired[list[str]]
    apply_immediately: NotRequired[bool]
    master_user_password: NotRequired[str]
    deletion_protection: NotRequired[bool]
