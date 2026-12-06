from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDbClusterEndpointOutput(SdkBaseModel):
    db_cluster_endpoint_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterEndpointIdentifier")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    db_cluster_endpoint_arn: Optional[str] = Field(default=UNSET, alias="DBClusterEndpointArn")
    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    endpoint_type: Optional[str] = Field(default=UNSET, alias="EndpointType")
    custom_endpoint_type: Optional[str] = Field(default=UNSET, alias="CustomEndpointType")


class CreateDbClusterEndpointOutputDict(TypedDict):
    db_cluster_endpoint_identifier: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    db_cluster_endpoint_arn: NotRequired[str]
    endpoint: NotRequired[str]
    status: NotRequired[str]
    endpoint_type: NotRequired[str]
    custom_endpoint_type: NotRequired[str]
