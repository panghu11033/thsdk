from __future__ import annotations

from collections.abc import Mapping
from dataclasses import fields
from datetime import date, datetime
from enum import Enum
from functools import lru_cache
from math import isfinite
from types import UnionType
from typing import Any, TypeVar, get_args, get_origin, get_type_hints

from ._market_time import _SHANGHAI


_RecordT = TypeVar("_RecordT", bound="QuoteRecord")
_NoneType = type(None)


class QuoteRecord:
    """Base for native and Python query records."""

    __slots__ = ()

    @classmethod
    def from_dict(cls: type[_RecordT], data: Mapping[str, Any]) -> _RecordT:
        return decode_result(cls, data)

    def to_dict(self) -> dict[str, Any]:
        return encode_record(self)


def encode_record(value: Any, *, request: bool = False) -> Any:
    if isinstance(value, QuoteRecord):
        return {
            field.metadata.get("json", field.name): encode_record(getattr(value, field.name), request=request)
            for field in fields(value)
            if not request or getattr(value, field.name) is not None
        }
    if isinstance(value, Mapping):
        return {key: encode_record(item, request=request) for key, item in value.items() if not request or item is not None}
    if isinstance(value, (tuple, list)):
        return [encode_record(item, request=request) for item in value]
    if request:
        if isinstance(value, Enum):
            return value.value
        if isinstance(value, datetime):
            if value.tzinfo is None:
                value = value.replace(tzinfo=_SHANGHAI)
            return value.isoformat()
        if isinstance(value, date):
            return datetime.combine(value, datetime.min.time(), tzinfo=_SHANGHAI).isoformat()
    return value

@lru_cache(maxsize=None)
def _record_fields(record: type[QuoteRecord]) -> dict[str, tuple[str, Any]]:
    hints = get_type_hints(record)
    return {
        field.metadata.get("json", field.name): (field.name, hints[field.name])
        for field in fields(record)
    }


def decode_result(annotation: Any, data: Any, path: str = "data") -> Any:
    """Construct nested records and preserve nulls and dynamic JSON values."""
    if annotation is Any:
        return data

    origin = get_origin(annotation)
    if origin is UnionType:
        value_type, null_type = get_args(annotation)
        if null_type is not _NoneType:
            raise TypeError(f"unsupported result type at {path}")
        if data is None:
            return None
        return decode_result(value_type, data, path)

    if isinstance(annotation, type) and issubclass(annotation, QuoteRecord):
        if not isinstance(data, Mapping):
            raise TypeError(f"{path} must be a JSON object")
        schema = _record_fields(annotation)
        values = {}
        for key, value in data.items():
            if key not in schema:
                raise TypeError(f"unexpected field {path}.{key}")
            name, field_type = schema[key]
            values[name] = decode_result(field_type, value, f"{path}.{key}")
        return annotation(**values)

    if origin is list and isinstance(data, list):
        (item_type,) = get_args(annotation)
        return [
            decode_result(item_type, item, f"{path}[{index}]")
            for index, item in enumerate(data)
        ]

    if origin is dict and isinstance(data, Mapping):
        key_type, value_type = get_args(annotation)
        return {
            key_type(key): decode_result(value_type, value, f"{path}.{key}")
            for key, value in data.items()
        }

    if annotation is float and type(data) in (int, float) and isfinite(data):
        return float(data)
    if annotation is datetime and isinstance(data, datetime) and data.utcoffset() is not None:
        return data
    if annotation in (str, int, bool) and type(data) is annotation:
        return data
    raise TypeError(f"unexpected JSON value at {path} for {annotation}")
