from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointType(str, Enum):
    READER = "READER"
    ANY = "ANY"

    __str__ = str.__str__


EndpointTypeOrStr: TypeAlias = Annotated[EndpointType | str, open_enum_validator(EndpointType)]
