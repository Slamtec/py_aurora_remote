# /*
#  *  SLAMTEC Aurora
#  *  Copyright 2013 - 2026 SLAMTEC Co., Ltd.
#  *
#  *  http://www.slamtec.com
#  *
#  *  Aurora Remote SDK Python
#  *  File: python_bindings/slamtec_aurora_sdk/_native.py
#  *
#  */
"""Validation and result handling shared by the Python wrappers."""

import math
import operator

from .exceptions import ConnectionError, error_code_to_exception
from .transform_manager import _coerce_pose_se3


def check(code, operation):
    if code:
        raise error_code_to_exception(code, "{} failed (SDK code {})".format(operation, code))


def session(controller):
    if controller.session_handle is None or not controller.is_connected():
        raise ConnectionError("Not connected to an Aurora device")
    return controller.session_handle


def integer(value, name, low=0, high=2**64 - 1):
    value = operator.index(value)
    if not low <= value <= high:
        raise ValueError("{} must be in [{}, {}]".format(name, low, high))
    return value


def timeout(value):
    return integer(value, "timeout_ms")


def text(value, limit, field="name"):
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError("{} must be a non-empty string without NUL".format(field))
    encoded = value.encode("utf-8")
    if len(encoded) >= limit:
        raise ValueError("{} must use fewer than {} UTF-8 bytes".format(field, limit))
    return encoded


def pose_se3(value, *, poi=False):
    pose = _coerce_pose_se3(value)
    if not all(math.isfinite(x) and abs(x) <= 3.4028234663852886e38
               for x in pose.position + pose.rotation):
        raise ValueError("Pose components must be finite and fit in float32")
    if poi:
        # The native POI API normalizes any usable quaternion internally.
        if math.sqrt(sum(x*x for x in pose.rotation)) < 1e-4:
            raise ValueError("Degenerate POI quaternion")
        return pose
    if not math.isclose(sum(x*x for x in pose.rotation), 1.0, abs_tol=1e-4):
        raise ValueError("Expected a unit quaternion in (x, y, z, w) order")
    return pose


def read_buffers(fetch, operation):
    """Query frame sizes, then fetch every output of a capture in a single call."""
    import ctypes
    from .data_types import ERRORCODE_INSUFFICIENT_BUFFER, ERRORCODE_INVALID_ARGUMENT
    from .exceptions import AuroraSDKError

    for _ in range(3):
        code, sizes = fetch(None)
        check(code, operation)
        buffers = [ctypes.create_string_buffer(size) if size else None for size in sizes]
        code, used = fetch(buffers)
        # Models, resolution and confidence availability can change between calls.
        if any(n > cap for n, cap in zip(used, sizes)) and code in (
                0, ERRORCODE_INSUFFICIENT_BUFFER, ERRORCODE_INVALID_ARGUMENT):
            continue
        check(code, operation)
        return tuple(buf[:n] if n else b"" for buf, n in zip(buffers, used))
    raise AuroraSDKError("Frame size kept changing during " + operation,
                         ERRORCODE_INSUFFICIENT_BUFFER)
