# dashcam_recorder

Dashcam recorder management for Aurora SDK.

## Import

```python
from slamtec_aurora_sdk import dashcam_recorder
```

## Classes

### DashcamStorageInfo

Wrapper around a dashcam storage info handle.

#### Properties

**path**

**sessions**

#### Methods

`is_valid(self)`

`close(self)`

`has_storage_status(self)`

`get_storage_status(self)`

`get_session_count(self)`

`get_session(self, index)`

`has_current_session(self)`

`get_current_session(self)`

#### Special Methods

`__init__(self, handle, c_bindings=None)`

`__del__(self)`

### DashcamRecorderManager

Monitor and control the device dashcam recorder.

#### Methods

`get_status(self, timeout_ms=5000)`

`get_storage_info(self, timeout_ms=5000)`

`set_enable(self, enable, timeout_ms=5000)`

`set_size_limit(self, size_limit_gb, timeout_ms=5000)`

`invalidate_sessions(self, timeout_ms=10000)`

#### Special Methods

`__init__(self, controller, c_bindings=None)`
