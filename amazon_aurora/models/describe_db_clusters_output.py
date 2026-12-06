from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_db_clusters_result import DescribeDbClustersResult, DescribeDbClustersResultDict


class DescribeDbClustersOutput(SdkBaseModel):
    describe_db_clusters_result: Optional[DescribeDbClustersResult] = Field(
        default=UNSET, alias="DescribeDBClustersResult"
    )


class DescribeDbClustersOutputDict(TypedDict):
    describe_db_clusters_result: NotRequired[DescribeDbClustersResultDict]
