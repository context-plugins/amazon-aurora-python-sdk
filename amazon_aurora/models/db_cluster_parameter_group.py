from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterParameterGroup(SdkBaseModel):
    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    db_parameter_group_family: Optional[str] = Field(default=UNSET, alias="DBParameterGroupFamily")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    db_cluster_parameter_group_arn: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupArn")


class DbClusterParameterGroupDict(TypedDict):
    db_cluster_parameter_group_name: NotRequired[str]
    db_parameter_group_family: NotRequired[str]
    description: NotRequired[str]
    db_cluster_parameter_group_arn: NotRequired[str]
