# transform_manager

Transform manager for Aurora SDK.

## Import

```python
from slamtec_aurora_sdk import transform_manager
```

## Classes

### TransformManager

Manage configurable device transforms.

#### Methods

`close(self)`

`get_all_transform_names(self, timeout_ms=5000)`

`get_transform(self, name, timeout_ms=5000)`

`set_transform(self, name, pose, timeout_ms=5000)`

`reset_transform(self, name, timeout_ms=5000)`

`has_transform(self, name, timeout_ms=5000)`

`refresh(self, timeout_ms=5000)`

#### Special Methods

`__init__(self, controller, c_bindings=None)`

`__del__(self)`
