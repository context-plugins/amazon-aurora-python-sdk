from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_db_instances_result import DescribeDbInstancesResult, DescribeDbInstancesResultDict


class DescribeDbInstancesOutput(SdkBaseModel):
    describe_db_instances_result: Optional[DescribeDbInstancesResult] = Field(
        default=UNSET, alias="DescribeDBInstancesResult"
    )


class DescribeDbInstancesOutputDict(TypedDict):
    describe_db_instances_result: NotRequired[DescribeDbInstancesResultDict]
