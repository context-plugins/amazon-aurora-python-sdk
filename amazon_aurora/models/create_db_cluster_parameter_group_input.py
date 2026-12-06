from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateDbClusterParameterGroupInput(SdkBaseModel):
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    db_parameter_group_family: str = Field(alias="DBParameterGroupFamily")
    description: str = Field(alias="Description")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")


class CreateDbClusterParameterGroupInputDict(TypedDict):
    db_cluster_parameter_group_name: str
    db_parameter_group_family: str
    description: str
    tags: NotRequired[list[TagModelDict]]
