from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class DbInstance(SdkBaseModel):
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    db_instance_status: Optional[str] = Field(default=UNSET, alias="DBInstanceStatus")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    endpoint: Optional[Endpoint] = Field(default=UNSET, alias="Endpoint")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")


class DbInstanceDict(TypedDict):
    db_instance_identifier: NotRequired[str]
    db_instance_class: NotRequired[str]
    engine: NotRequired[str]
    db_instance_status: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    endpoint: NotRequired[EndpointDict]
    availability_zone: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    storage_encrypted: NotRequired[bool]
