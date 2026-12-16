# /*
#  *  SLAMTEC Aurora
#  *  Copyright 2013 - 2026 SLAMTEC Co., Ltd.
#  *
#  *  http://www.slamtec.com
#  *
#  *  Aurora Remote SDK Python
#  *  File: python_bindings/slamtec_aurora_sdk/poi.py
#  *
#  */
"""Points of interest in the active map. Select a POI by positive integer ID or UTF-8 name."""

import ctypes as c
import logging

from . import _native, data_types as dt
from .c_bindings import get_c_bindings
from .exceptions import AuroraSDKError


class POIError(AuroraSDKError):
    """A single POI operation failed. Inspect error_code and the more specific status."""

    def __init__(self, operation, code, status):
        super().__init__("{} failed (SDK code {}, POI status {})".format(operation, code, status), code)
        self.status = status


def _selector(target):
    out = dt.POISelector()
    if isinstance(target, str):
        out.name = _native.text(target, dt.POI_NAME_MAX_LEN)
    else:
        out.poi_id = _native.integer(target, "poi_id", 1)
    return out


def _property(value):
    return _native.integer(value, "property", -(2**31), 2**31-1)


def _update(target, name=None, pose=None, property=None):
    record = dt.POIUpdate()
    record.target = _selector(target)
    if name is not None:
        record.name = _native.text(name, dt.POI_NAME_MAX_LEN)
        record.fields |= dt.POI_FIELD_NAME
    if pose is not None:
        record.pose = _native.pose_se3(pose, poi=True)
        record.fields |= dt.POI_FIELD_POSE
    if property is not None:
        record.property = _property(property)
        record.fields |= dt.POI_FIELD_PROPERTY
    if not record.fields:
        raise ValueError("Supply a new name, pose or property")
    return record


class POIManager:
    """Read, edit and monitor points of interest. Single-item failures raise POIError."""

    def __init__(self, controller, c_bindings=None):
        self._controller = controller
        self._lib = (c_bindings or get_c_bindings()).lib
        # The callback must stay alive even if this wrapper is collected first.
        self._monitors = controller._poi_monitors

    def _handle(self):
        return _native.session(self._controller)

    def _one(self, operation, timeout_ms, *args):
        status = c.c_uint32(dt.POI_STATUS_FAILED)
        fn = getattr(self._lib, "slamtec_aurora_sdk_poi_" + operation)
        code = fn(self._handle(), *args, c.byref(status), _native.timeout(timeout_ms))
        if code or status.value != dt.POI_STATUS_OK:
            raise POIError(operation, code, status.value)

    def add(self, name, pose, property=0, timeout_ms=5000):
        """Create a POI at a map-frame pose. Use None for a device-assigned name.

        Names may use up to 63 UTF-8 bytes. The device must have a keyframe
        to anchor the POI. Returns POIInfo with the assigned poi_id.
        """
        result = dt.POIInfo()
        raw = None if name is None or name == "" else _native.text(name, dt.POI_NAME_MAX_LEN)
        self._one("add", timeout_ms, raw, c.byref(_native.pose_se3(pose, poi=True)),
                  _property(property), c.byref(result))
        return result

    def get(self, target, use_cache=False, timeout_ms=5000):
        """Look up an integer ID or name. Inspect flags for POI_FLAG_POSE_STALE."""
        info = dt.POIInfo()
        self._one("get", timeout_ms, c.byref(_selector(target)), c.byref(info), int(bool(use_cache)))
        return info

    def get_list(self, use_cache=False, timeout_ms=5000):
        """Copy the current POI list and free the native list handle."""
        error = c.c_int()
        handle = self._lib.slamtec_aurora_sdk_poi_get_list(
            self._handle(), int(bool(use_cache)), _native.timeout(timeout_ms), c.byref(error))
        if not handle:
            _native.check(error.value or dt.ERRORCODE_OP_FAILED, "poi_get_list")
        try:
            _native.check(error.value, "poi_get_list")
            count = self._lib.slamtec_aurora_sdk_poi_list_get_count(handle)
            if count < 0:
                raise AuroraSDKError("Invalid POI list")
            items = []
            for i in range(count):
                item = dt.POIInfo()
                _native.check(self._lib.slamtec_aurora_sdk_poi_list_get_item(handle, i, c.byref(item)),
                              "poi_list_get_item")
                items.append(item)
            return items
        finally:
            self._lib.slamtec_aurora_sdk_poi_list_destroy(handle)

    def update(self, target, name=None, pose=None, property=None, timeout_ms=5000):
        """Change only the supplied fields of one POI and return the updated POIInfo."""
        changes = _update(target, name, pose, property)
        result = dt.POIInfo()
        self._one("update", timeout_ms, c.byref(changes), c.byref(result))
        return result

    def remove(self, target, timeout_ms=5000):
        """Remove one POI by ID or name."""
        self._one("remove", timeout_ms, c.byref(_selector(target)))
        return True

    def clear(self, timeout_ms=5000):
        """Remove all POIs from the active map."""
        self._one("clear", timeout_ms)
        return True

    @staticmethod
    def _batch_results(code, actual, results):
        # The native API returns a nonzero aggregate code even for partial success.
        if not actual.value:
            _native.check(code, "POI batch")
        if actual.value != len(results):
            raise AuroraSDKError("Incomplete POI result array", code or dt.ERRORCODE_OP_FAILED)
        return list(results)

    def get_multi(self, targets, use_cache=False, timeout_ms=5000):
        """Return (POIInfo or None, POIItemResult) pairs in request order, including failures."""
        if isinstance(targets, (str, bytes)):
            raise TypeError("Pass a sequence of POI names or IDs")
        items = [_selector(target) for target in targets]
        n = len(items)
        if not n:
            return []
        output, results, actual = (dt.POIInfo*n)(), (dt.POIItemResult*n)(), c.c_size_t()
        code = self._lib.slamtec_aurora_sdk_poi_get_multi(
            self._handle(), (dt.POISelector*n)(*items), n, output, n, c.byref(actual),
            results, n, int(bool(use_cache)), _native.timeout(timeout_ms))
        statuses = self._batch_results(code, actual, results)
        return [(item if status.status == dt.POI_STATUS_OK else None, status)
                for item, status in zip(output, statuses)]

    def _mutate(self, operation, records, timeout_ms):
        n = len(records)
        if not n:
            return []
        results, actual = (dt.POIItemResult*n)(), c.c_size_t()
        fn = getattr(self._lib, "slamtec_aurora_sdk_poi_" + operation)
        code = fn(self._handle(), (type(records[0])*n)(*records), n, results, n,
                  c.byref(actual), _native.timeout(timeout_ms))
        return self._batch_results(code, actual, results)

    def update_multi(self, updates, timeout_ms=5000):
        """Apply dictionaries of target and changed fields. Inspect each POIItemResult.status."""
        return self._mutate("update_multi", [_update(**entry) for entry in updates], timeout_ms)

    def remove_multi(self, targets, timeout_ms=5000):
        """Remove a sequence of IDs or names. Return one POIItemResult per target."""
        if isinstance(targets, (str, bytes)):
            raise TypeError("Pass a sequence of POI names or IDs")
        return self._mutate("remove_multi", [_selector(x) for x in targets], timeout_ms)

    def set_cache_lifetime(self, lifetime_ms):
        """Set the POI cache lifetime in milliseconds for this client."""
        _native.check(self._lib.slamtec_aurora_sdk_poi_set_cache_lifetime(
            self._handle(), _native.integer(lifetime_ms, "lifetime_ms")), "poi_set_cache_lifetime")

    def get_cache_lifetime(self):
        """Return the POI cache lifetime in milliseconds."""
        value = c.c_uint64()
        _native.check(self._lib.slamtec_aurora_sdk_poi_get_cache_lifetime(
            self._handle(), c.byref(value)), "poi_get_cache_lifetime")
        return value.value

    def refresh_cache(self, timeout_ms=5000):
        """Refresh the local POI cache from the connected device."""
        _native.check(self._lib.slamtec_aurora_sdk_poi_refresh_cache(
            self._handle(), _native.timeout(timeout_ms)), "poi_refresh_cache")

    def register_update_monitor(self, callback, target=None):
        """Return a monitor ID. Omit target for all POIs, including future additions.

        callback(event, poi) receives a copied POIInfo on an SDK thread. Enqueue it
        and return promptly. Do not issue blocking SDK requests from a callback.
        """
        if not callable(callback):
            raise TypeError("callback must be callable")

        def deliver(_, event, info):
            try:
                callback(event, dt.POIInfo.from_buffer_copy(info.contents))
            except Exception:
                logging.getLogger(__name__).exception("POI monitor callback failed")

        native = dt.POIUpdateCallback(deliver)
        selector = None if target is None else c.byref(_selector(target))
        monitor_id = c.c_uint64()
        _native.check(self._lib.slamtec_aurora_sdk_poi_register_update_monitor(
            self._handle(), selector, native, None, c.byref(monitor_id)), "poi_register_update_monitor")
        self._monitors[monitor_id.value] = native
        return monitor_id.value

    def unregister_update_monitor(self, monitor_id):
        """Wait for in-flight delivery to finish, then release the callback."""
        monitor_id = _native.integer(monitor_id, "monitor_id", 1)
        if monitor_id not in self._monitors or self._controller.session_handle is None:
            return False
        _native.check(self._lib.slamtec_aurora_sdk_poi_unregister_update_monitor(
            self._controller.session_handle, monitor_id), "poi_unregister_update_monitor")
        self._monitors.pop(monitor_id, None)
        return True

    def close(self):
        """Unregister remaining monitors before disconnecting the session."""
        for monitor_id in list(self._monitors):
            self.unregister_update_monitor(monitor_id)
