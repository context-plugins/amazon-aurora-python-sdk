from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_db_cluster_parameter_group_result import (
    CreateDbClusterParameterGroupResult,
    CreateDbClusterParameterGroupResultDict,
)


class CreateDbClusterParameterGroupOutput(SdkBaseModel):
    create_db_cluster_parameter_group_result: Optional[CreateDbClusterParameterGroupResult] = Field(
        default=UNSET, alias="CreateDBClusterParameterGroupResult"
    )


class CreateDbClusterParameterGroupOutputDict(TypedDict):
    create_db_cluster_parameter_group_result: NotRequired[CreateDbClusterParameterGroupResultDict]
