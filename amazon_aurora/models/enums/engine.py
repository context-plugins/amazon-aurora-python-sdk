from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Engine(str, Enum):
    AURORA_MYSQL = "aurora-mysql"
    AURORA_POSTGRESQL = "aurora-postgresql"

    __str__ = str.__str__


EngineOrStr: TypeAlias = Annotated[Engine | str, open_enum_validator(Engine)]
