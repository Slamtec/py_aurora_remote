# timesync

Standalone time synchronization client for Aurora SDK.

## Import

```python
from slamtec_aurora_sdk import timesync
```

## Classes

### TimeSyncClient

Standalone Aurora time synchronization client.

#### Methods

`get_default_options(cls, c_bindings=None)`

`close(self)`

`connect(self, server_address, server_port=TIMESYNC_DEFAULT_PORT)`

`set_options(self, options)`

`initialize(self)`

`is_synchronized(self)`

`is_running(self)`

`translate_timestamp(self, aurora_timestamp_ns)`

`get_quality(self)`

`get_current_server_timestamp(self, timeout_ms=1000)`

`stop(self)`

`get_wallclock_offset(self, timeout_ms=1000)`

`sync_server_wallclock(self, timeout_ms=1000)`

`evaluate_wallclock_accuracy(self, timeout_ms=1000)`

#### Special Methods

`__init__(self, domain, c_bindings=None)`

`__enter__(self)`

`__exit__(self, exc_type, exc_val, exc_tb)`

`__del__(self)`
