# persistent_config

Persistent configuration management for Aurora SDK.

## Import

```python
from slamtec_aurora_sdk import persistent_config
```

## Classes

### ConfigData

JSON-backed config data wrapper for persistent configuration APIs.

#### Properties

**handle**

#### Methods

`is_valid(self)`

`close(self)`

`load_from_string(self, json_string)`

`dump_to_string(self)`

`load_from_file(self, file_path)`

`save_to_file(self, file_path)`

`to_object(self)`

`from_string(cls, json_string, c_bindings=None)`

`from_object(cls, value, c_bindings=None)`

#### Special Methods

`__init__(self, c_bindings=None, handle=None, owned=True)`

`__del__(self)`

### PersistentConfigManager

Manager for device persistent configuration entries.

#### Methods

`enum_all_entries(self, timeout_ms=5000)`

`get_config_data(self, filter_path, timeout_ms=5000)`

`get_config(self, filter_path, timeout_ms=5000)`

`get_config_object(self, filter_path, timeout_ms=5000)`

`set_config(self, filter_path, key, config, timeout_ms=5000)`

`reset_config(self, filter_path, timeout_ms=5000)`

`reset_all_config(self, timeout_ms=5000)`

#### Special Methods

`__init__(self, controller, c_bindings=None)`
