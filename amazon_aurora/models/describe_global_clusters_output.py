from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .describe_global_clusters_result import DescribeGlobalClustersResult, DescribeGlobalClustersResultDict


class DescribeGlobalClustersOutput(SdkBaseModel):
    describe_global_clusters_result: Optional[DescribeGlobalClustersResult] = Field(
        default=UNSET, alias="DescribeGlobalClustersResult"
    )


class DescribeGlobalClustersOutputDict(TypedDict):
    describe_global_clusters_result: NotRequired[DescribeGlobalClustersResultDict]
