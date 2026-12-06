from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalClusterMember(SdkBaseModel):
    db_cluster_arn: Optional[str] = Field(default=UNSET, alias="DBClusterArn")
    readers: Optional[list[str]] = Field(default=UNSET, alias="Readers")
    is_writer: Optional[bool] = Field(default=UNSET, alias="IsWriter")


class GlobalClusterMemberDict(TypedDict):
    db_cluster_arn: NotRequired[str]
    readers: NotRequired[list[str]]
    is_writer: NotRequired[bool]
