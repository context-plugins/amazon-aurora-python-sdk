from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDbInstanceInput(SdkBaseModel):
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    skip_final_snapshot: Optional[bool] = Field(default=UNSET, alias="SkipFinalSnapshot")
    final_db_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="FinalDBSnapshotIdentifier")


class DeleteDbInstanceInputDict(TypedDict):
    db_instance_identifier: str
    skip_final_snapshot: NotRequired[bool]
    final_db_snapshot_identifier: NotRequired[str]
