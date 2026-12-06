from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.endpoint_type import EndpointTypeOrStr
from .tag_model import TagModel, TagModelDict


class CreateDbClusterEndpointInput(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    db_cluster_endpoint_identifier: str = Field(alias="DBClusterEndpointIdentifier")
    endpoint_type: EndpointTypeOrStr = Field(alias="EndpointType")
    static_members: Optional[list[str]] = Field(default=UNSET, alias="StaticMembers")
    excluded_members: Optional[list[str]] = Field(default=UNSET, alias="ExcludedMembers")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class CreateDbClusterEndpointInputDict(TypedDict):
    db_cluster_identifier: str
    db_cluster_endpoint_identifier: str
    endpoint_type: EndpointTypeOrStr
    static_members: NotRequired[list[str]]
    excluded_members: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
