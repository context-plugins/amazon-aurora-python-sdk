from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .db_cluster_member import DbClusterMember, DbClusterMemberDict
from .vpc_security_group_membership import VpcSecurityGroupMembership, VpcSecurityGroupMembershipDict


class DbCluster(SdkBaseModel):
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    db_cluster_arn: Optional[str] = Field(default=UNSET, alias="DBClusterArn")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    reader_endpoint: Optional[str] = Field(default=UNSET, alias="ReaderEndpoint")
    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    db_cluster_parameter_group: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroup")
    db_subnet_group: Optional[str] = Field(default=UNSET, alias="DBSubnetGroup")
    vpc_security_groups: Optional[list[VpcSecurityGroupMembership]] = Field(default=UNSET, alias="VpcSecurityGroups")
    cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ClusterCreateTime")
    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    db_cluster_members: Optional[list[DbClusterMember]] = Field(default=UNSET, alias="DBClusterMembers")


class DbClusterDict(TypedDict):
    db_cluster_identifier: NotRequired[str]
    db_cluster_arn: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    endpoint: NotRequired[str]
    reader_endpoint: NotRequired[str]
    multi_az: NotRequired[bool]
    database_name: NotRequired[str]
    backup_retention_period: NotRequired[int]
    db_cluster_parameter_group: NotRequired[str]
    db_subnet_group: NotRequired[str]
    vpc_security_groups: NotRequired[list[VpcSecurityGroupMembershipDict]]
    cluster_create_time: NotRequired[RFC3339DateTime]
    master_username: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    db_cluster_members: NotRequired[list[DbClusterMemberDict]]
