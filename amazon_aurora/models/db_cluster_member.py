from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterMember(SdkBaseModel):
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    is_cluster_writer: Optional[bool] = Field(default=UNSET, alias="IsClusterWriter")
    db_cluster_parameter_group_status: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupStatus")
    promotion_tier: Optional[int] = Field(default=UNSET, alias="PromotionTier")


class DbClusterMemberDict(TypedDict):
    db_instance_identifier: NotRequired[str]
    is_cluster_writer: NotRequired[bool]
    db_cluster_parameter_group_status: NotRequired[str]
    promotion_tier: NotRequired[int]
