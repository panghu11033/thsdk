from __future__ import annotations

from math import isfinite
from typing import Any

from ._records import decode_result, encode_record
from .exceptions import APIError
from .session import _get_client


def _timeout(value: float | None) -> float | None:
    if value is not None and (
        isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or not 0 < value <= 600
    ):
        raise ValueError("timeout 必须大于 0 且不超过 600 秒")
    return value


def call_quote(
    method: str,
    params: dict[str, Any] | None,
    *,
    timeout: float | None,
    public: bool = False,
) -> Any:
    from .quotes import _RESULT_TYPES

    result_type = _RESULT_TYPES[method]
    args = encode_record(params, request=True)
    client = _get_client()
    request = client._request_public if public else client._request
    try:
        result = request(method, args, timeout=_timeout(timeout))
    except APIError as exc:
        if exc.data is not None:
            exc.data = decode_result(result_type, exc.data)
        raise
    return decode_result(result_type, result)
