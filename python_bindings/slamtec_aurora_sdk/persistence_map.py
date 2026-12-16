# /*
#  *  SLAMTEC Aurora
#  *  Copyright 2013 - 2026 SLAMTEC Co., Ltd.
#  *
#  *  http://www.slamtec.com
#  *
#  *  Aurora Remote SDK Python
#  *  File: python_bindings/slamtec_aurora_sdk/persistence_map.py
#  *
#  */
"""Manage maps stored on the device. Host file transfers use MapManager."""

import ctypes as c

from . import _native, data_types as dt
from .c_bindings import get_c_bindings
from .exceptions import AuroraSDKError


class PersistenceMapManager:
    """Device storage operations. Use get_status() to track asynchronous work."""

    def __init__(self, controller, c_bindings=None):
        self._controller = controller
        self._lib = (c_bindings or get_c_bindings()).lib

    def _call(self, operation, *args):
        fn = getattr(self._lib, "slamtec_aurora_sdk_persistence_map_" + operation)
        _native.check(fn(_native.session(self._controller), *args), operation)

    def get_status(self, timeout_ms=5000):
        """Return PersistenceMapStatus with storage, auto-load, operation and progress fields."""
        result = dt.PersistenceMapStatus()
        self._call("get_status", c.byref(result), _native.timeout(timeout_ms))
        return result

    def get_map_list(self, timeout_ms=5000):
        """Copy the device directory into a list of PersistenceMapFileInfo records."""
        handle = self._lib.slamtec_aurora_sdk_persistence_map_get_map_list(
            _native.session(self._controller), _native.timeout(timeout_ms))
        if not handle:
            raise AuroraSDKError("Could not read the device map list")
        try:
            count = self._lib.slamtec_aurora_sdk_persistence_map_list_get_count(handle)
            if count < 0:
                raise AuroraSDKError("Invalid device map list")
            maps = []
            for i in range(count):
                info = dt.PersistenceMapFileInfo()
                _native.check(self._lib.slamtec_aurora_sdk_persistence_map_list_get_map(
                    handle, i, c.byref(info)), "read map entry")
                maps.append(info)
            return maps
        finally:
            self._lib.slamtec_aurora_sdk_persistence_map_list_destroy(handle)

    def _operation(self, name, timeout_ms, *args):
        result = dt.PersistenceMapOpResponse()
        self._call(name, *args, c.byref(result), _native.timeout(timeout_ms))
        return result

    def save_map(self, filename=None, timeout_ms=5000):
        """Save on the device. Pass None for an auto-generated name. Check response.success."""
        name = None if filename is None else _native.text(filename, 256, "filename")
        return self._operation("save", timeout_ms, name)

    def load_map(self, filename, resume_pose=None, timeout_ms=5000):
        """Load a device file with an optional SE3 resume pose. This changes the active map."""
        name = _native.text(filename, 256, "filename")
        if resume_pose is None:
            return self._operation("load", timeout_ms, name)
        return self._operation("load_with_pose", timeout_ms, name, c.byref(_native.pose_se3(resume_pose)))

    def delete_map(self, filename, timeout_ms=5000):
        """Delete a stored device map. Check response.success and response.message."""
        return self._operation("delete", timeout_ms, _native.text(filename, 256, "filename"))

    def rename_map(self, filename, new_filename, timeout_ms=5000):
        """Rename a device file. Returns PersistenceMapOpResponse."""
        return self._operation("rename", timeout_ms, _native.text(filename, 256, "filename"),
                               _native.text(new_filename, 256, "new_filename"))

    def set_auto_load(self, enabled, filename=None, timeout_ms=5000):
        """Enable startup loading of a named device file or disable it without a filename."""
        name = _native.text(filename, 256, "filename") if enabled or filename is not None else None
        self._call("set_auto_load", int(bool(enabled)), name, _native.timeout(timeout_ms))
        return True

    def set_auto_load_options(self, poi_name=None, pose=None, timeout_ms=5000):
        """Select a startup POI or pose. Omit both to clear just the startup pose setting."""
        options = dt.PersistenceMapAutoLoadOptions()
        if poi_name is not None and pose is not None:
            raise ValueError("Specify either poi_name or pose")
        if poi_name is not None:
            options.pose_mode = dt.MAP_AUTO_LOAD_POSE_MODE_POI
            options.poi_name = _native.text(poi_name, dt.POI_NAME_MAX_LEN, "poi_name")
        elif pose is not None:
            options.pose_mode = dt.MAP_AUTO_LOAD_POSE_MODE_POSE
            options.pose = _native.pose_se3(pose)
        self._call("set_auto_load_options", c.byref(options), _native.timeout(timeout_ms))
        return True
