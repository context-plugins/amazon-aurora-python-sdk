from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.engine import EngineOrStr
from .tag_model import TagModel, TagModelDict


class CreateDbInstanceInput(SdkBaseModel):
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    db_instance_class: str = Field(alias="DBInstanceClass")
    engine: EngineOrStr = Field(alias="Engine")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    promotion_tier: Optional[int] = Field(default=UNSET, alias="PromotionTier")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class CreateDbInstanceInputDict(TypedDict):
    db_instance_identifier: str
    db_instance_class: str
    engine: EngineOrStr
    db_cluster_identifier: str
    availability_zone: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    auto_minor_version_upgrade: NotRequired[bool]
    promotion_tier: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
