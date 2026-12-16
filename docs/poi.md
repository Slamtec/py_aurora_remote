# poi

Points of interest in the active map. Select a POI by positive integer ID or UTF-8 name.

## Import

```python
from slamtec_aurora_sdk import poi
```

## Classes

### POIError

**Inherits from:** AuroraSDKError

A single POI operation failed. Inspect error_code and the more specific status.

#### Special Methods

`__init__(self, operation, code, status)`

### POIManager

Read, edit and monitor points of interest. Single-item failures raise POIError.

#### Methods

`add(self, name, pose, property=0, timeout_ms=5000)`

Create a POI at a map-frame pose. Use None for a device-assigned name.

Names may use up to 63 UTF-8 bytes. The device must have a keyframe
to anchor the POI. Returns POIInfo with the assigned poi_id.

`get(self, target, use_cache=False, timeout_ms=5000)`

Look up an integer ID or name. Inspect flags for POI_FLAG_POSE_STALE.

`get_list(self, use_cache=False, timeout_ms=5000)`

Copy the current POI list and free the native list handle.

`update(self, target, name=None, pose=None, property=None, timeout_ms=5000)`

Change only the supplied fields of one POI and return the updated POIInfo.

`remove(self, target, timeout_ms=5000)`

Remove one POI by ID or name.

`clear(self, timeout_ms=5000)`

Remove all POIs from the active map.

`get_multi(self, targets, use_cache=False, timeout_ms=5000)`

Return (POIInfo or None, POIItemResult) pairs in request order, including failures.

`update_multi(self, updates, timeout_ms=5000)`

Apply dictionaries of target and changed fields. Inspect each POIItemResult.status.

`remove_multi(self, targets, timeout_ms=5000)`

Remove a sequence of IDs or names. Return one POIItemResult per target.

`set_cache_lifetime(self, lifetime_ms)`

Set the POI cache lifetime in milliseconds for this client.

`get_cache_lifetime(self)`

Return the POI cache lifetime in milliseconds.

`refresh_cache(self, timeout_ms=5000)`

Refresh the local POI cache from the connected device.

`register_update_monitor(self, callback, target=None)`

Return a monitor ID. Omit target for all POIs, including future additions.

callback(event, poi) receives a copied POIInfo on an SDK thread. Enqueue it
and return promptly. Do not issue blocking SDK requests from a callback.

`unregister_update_monitor(self, monitor_id)`

Wait for in-flight delivery to finish, then release the callback.

`close(self)`

Unregister remaining monitors before disconnecting the session.

#### Special Methods

`__init__(self, controller, c_bindings=None)`
