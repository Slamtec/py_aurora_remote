# persistence_map

Manage maps stored on the device. Host file transfers use MapManager.

## Import

```python
from slamtec_aurora_sdk import persistence_map
```

## Classes

### PersistenceMapManager

Device storage operations. Use get_status() to track asynchronous work.

#### Methods

`get_status(self, timeout_ms=5000)`

Return PersistenceMapStatus with storage, auto-load, operation and progress fields.

`get_map_list(self, timeout_ms=5000)`

Copy the device directory into a list of PersistenceMapFileInfo records.

`save_map(self, filename=None, timeout_ms=5000)`

Save on the device. Pass None for an auto-generated name. Check response.success.

`load_map(self, filename, resume_pose=None, timeout_ms=5000)`

Load a device file with an optional SE3 resume pose. This changes the active map.

`delete_map(self, filename, timeout_ms=5000)`

Delete a stored device map. Check response.success and response.message.

`rename_map(self, filename, new_filename, timeout_ms=5000)`

Rename a device file. Returns PersistenceMapOpResponse.

`set_auto_load(self, enabled, filename=None, timeout_ms=5000)`

Enable startup loading of a named device file or disable it without a filename.

`set_auto_load_options(self, poi_name=None, pose=None, timeout_ms=5000)`

Select a startup POI or pose. Omit both to clear just the startup pose setting.

#### Special Methods

`__init__(self, controller, c_bindings=None)`
