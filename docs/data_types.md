# data_types

Data types and structures for Aurora SDK Python bindings.

## Import

```python
from slamtec_aurora_sdk import data_types
```

## Classes

### Vector3

**Inherits from:** ctypes.Structure

3D vector structure (slamtec_aurora_sdk_position3d_t).

#### Fields

- `x` — `ctypes.c_double`
- `y` — `ctypes.c_double`
- `z` — `ctypes.c_double`

#### Methods

`to_tuple(self)`

`to_numpy(self)`

### Quaternion

**Inherits from:** ctypes.Structure

Quaternion structure (slamtec_aurora_sdk_quaternion_t).

#### Fields

- `x` — `ctypes.c_double`
- `y` — `ctypes.c_double`
- `z` — `ctypes.c_double`
- `w` — `ctypes.c_double`

#### Methods

`to_tuple(self)`

`to_numpy(self)`

### EulerAngle

**Inherits from:** ctypes.Structure

Euler angle structure (slamtec_aurora_sdk_euler_angle_t).

#### Fields

- `roll` — `ctypes.c_double`
- `pitch` — `ctypes.c_double`
- `yaw` — `ctypes.c_double`

#### Methods

`to_tuple(self)`

`to_numpy(self)`

### Pose

**Inherits from:** ctypes.Structure

Pose structure with translation and rotation (slamtec_aurora_sdk_pose_t).

#### Fields

- `translation` — `Vector3`
- `rpy` — `EulerAngle`

#### Properties

**position**

**rotation**

### PoseSE3

**Inherits from:** ctypes.Structure

Pose structure in SE3 format (slamtec_aurora_sdk_pose_se3_t).

#### Fields

- `translation` — `Vector3`
- `quaternion` — `Quaternion`

#### Properties

**position**

**rotation**

### ConnectionInfo

**Inherits from:** ctypes.Structure

Connection info structure (slamtec_aurora_sdk_connection_info_t).

#### Fields

- `protocol_type` — `ctypes.c_char * 16`
- `address` — `ctypes.c_char * 64`
- `port` — `ctypes.c_uint16`

### ServerConnectionInfo

**Inherits from:** ctypes.Structure

Server connection info structure (slamtec_aurora_sdk_server_connection_info_t).

#### Fields

- `connection_info` — `ConnectionInfo * 8`
- `connection_count` — `ctypes.c_uint32`

### DeviceBasicInfo

**Inherits from:** ctypes.Structure

Device basic info structure (slamtec_aurora_sdk_device_basic_info_t).

#### Fields

- `model_major` — `ctypes.c_uint16`
- `model_sub` — `ctypes.c_uint16`
- `model_revision` — `ctypes.c_uint16`
- `firmware_version_string` — `ctypes.c_char * 32`
- `firmware_build_date` — `ctypes.c_char * 16`
- `firmware_build_time` — `ctypes.c_char * 16`
- `device_sn` — `ctypes.c_uint8 * 16`
- `device_name` — `ctypes.c_char * 16`
- `hwfeature_bitmaps` — `ctypes.c_uint64`
- `sensing_feature_bitmaps` — `ctypes.c_uint64`
- `swfeature_bitmaps` — `ctypes.c_uint64`
- `device_uptime_us` — `ctypes.c_uint64`

### ImageDesc

**Inherits from:** ctypes.Structure

Image description structure (slamtec_aurora_sdk_image_desc_t).

#### Fields

- `width` — `ctypes.c_uint32`
- `height` — `ctypes.c_uint32`
- `stride` — `ctypes.c_uint32`
- `format` — `ctypes.c_uint32`
- `data_size` — `ctypes.c_uint32`

### StereoImagePairDesc

**Inherits from:** ctypes.Structure

Stereo image pair description (slamtec_aurora_sdk_stereo_image_pair_desc_t).

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `is_stereo` — `ctypes.c_uint32`
- `left_image_desc` — `ImageDesc`
- `right_image_desc` — `ImageDesc`

### StereoImagePairBuffer

**Inherits from:** ctypes.Structure

Stereo image pair buffer (slamtec_aurora_sdk_stereo_image_pair_buffer_t).

#### Fields

- `imgdata_left` — `ctypes.c_void_p`
- `imgdata_right` — `ctypes.c_void_p`
- `imgdata_left_size` — `ctypes.c_size_t`
- `imgdata_right_size` — `ctypes.c_size_t`

### Keypoint

**Inherits from:** ctypes.Structure

Keypoint structure (slamtec_aurora_sdk_keypoint_t).

#### Fields

- `x` — `ctypes.c_float`
- `y` — `ctypes.c_float`
- `flags` — `ctypes.c_uint8`

### TrackingDataBuffer

**Inherits from:** ctypes.Structure

Tracking data buffer (slamtec_aurora_sdk_tracking_data_buffer_t).

#### Fields

- `imgdata_left` — `ctypes.c_void_p`
- `imgdata_left_size` — `ctypes.c_size_t`
- `imgdata_right` — `ctypes.c_void_p`
- `imgdata_right_size` — `ctypes.c_size_t`
- `keypoints_left` — `ctypes.POINTER(Keypoint)`
- `keypoints_left_buffer_count` — `ctypes.c_size_t`
- `keypoints_right` — `ctypes.POINTER(Keypoint)`
- `keypoints_right_buffer_count` — `ctypes.c_size_t`

### TrackingInfo

**Inherits from:** ctypes.Structure

Tracking info structure (slamtec_aurora_sdk_tracking_info_t).

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `left_image_desc` — `ImageDesc`
- `right_image_desc` — `ImageDesc`
- `is_stereo` — `ctypes.c_uint32`
- `tracking_status` — `ctypes.c_uint32`
- `pose` — `PoseSE3`
- `keypoints_left_count` — `ctypes.c_uint32`
- `keypoints_right_count` — `ctypes.c_uint32`
- `working_state` — `ctypes.c_uint32`
- `current_map_id` — `ctypes.c_uint32`

### LidarScanPoint

**Inherits from:** ctypes.Structure

Single LiDAR scan point.

#### Fields

- `x` — `ctypes.c_float`
- `y` — `ctypes.c_float`
- `distance` — `ctypes.c_float`
- `angle` — `ctypes.c_float`
- `quality` — `ctypes.c_uint8`

### LidarScanData

**Inherits from:** ctypes.Structure

LiDAR scan data header.

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `point_count` — `ctypes.c_size_t`
- `angle_min` — `ctypes.c_float`
- `angle_max` — `ctypes.c_float`
- `angle_increment` — `ctypes.c_float`
- `range_min` — `ctypes.c_float`
- `range_max` — `ctypes.c_float`

### VersionInfo

**Inherits from:** ctypes.Structure

SDK version info structure.

#### Fields

- `sdk_name` — `ctypes.c_char_p`
- `sdk_version_string` — `ctypes.c_char_p`
- `sdk_build_time` — `ctypes.c_char_p`
- `sdk_feature_flags` — `ctypes.c_uint32`

### SessionConfig

**Inherits from:** ctypes.Structure

Session configuration structure (slamtec_aurora_sdk_session_config_t).

#### Fields

- `version` — `ctypes.c_uint32`
- `creation_flags` — `ctypes.c_uint64`

### CameraMaskImageBuffer

**Inherits from:** ctypes.Structure

Camera mask image buffer (slamtec_aurora_sdk_camera_mask_image_buffer_t).

#### Fields

- `image_data` — `ctypes.c_void_p`
- `image_data_size` — `ctypes.c_size_t`

### DashcamStatus

**Inherits from:** ctypes.Structure

Dashcam recorder status (slamtec_aurora_sdk_dashcam_status_t).

#### Fields

- `enabled` — `ctypes.c_int`
- `recording` — `ctypes.c_int`
- `size_limit_gb` — `ctypes.c_float`
- `current_size_bytes` — `ctypes.c_uint64`
- `working_state` — `ctypes.c_uint32`
- `working_message` — `ctypes.c_char * 256`
- `working_timestamp` — `ctypes.c_uint64`

#### Properties

**message**

### DashcamStorageStatus

**Inherits from:** ctypes.Structure

Dashcam storage status (slamtec_aurora_sdk_dashcam_storage_status_t).

#### Fields

- `external_storage_present` — `ctypes.c_int`
- `external_storage_mounted` — `ctypes.c_int`
- `using_external_storage` — `ctypes.c_int`
- `total_space_bytes` — `ctypes.c_uint64`
- `free_space_bytes` — `ctypes.c_uint64`
- `used_by_dashcam_bytes` — `ctypes.c_uint64`
- `last_update_time` — `ctypes.c_uint64`

### DashcamSessionInfo

**Inherits from:** ctypes.Structure

Dashcam session info (slamtec_aurora_sdk_dashcam_session_info_t).

#### Fields

- `session_id` — `ctypes.c_uint32`
- `start_time` — `ctypes.c_uint64`
- `end_time` — `ctypes.c_uint64`
- `size` — `ctypes.c_uint64`
- `start_blob_index` — `ctypes.c_uint64`
- `end_blob_index` — `ctypes.c_uint64`
- `blob_idx_count` — `ctypes.c_uint64`

### PoseCovariance

**Inherits from:** ctypes.Structure

Raw pose covariance matrix (slamtec_aurora_sdk_pose_covariance_t).

#### Fields

- `covariance_matrix` — `ctypes.c_float * 36`

#### Methods

`to_list(self)`

`to_numpy(self)`

`copy(self)`

`to_readable(self)`

### PoseCovarianceReadable

**Inherits from:** ctypes.Structure

Human-readable pose covariance metrics (slamtec_aurora_sdk_pose_covariance_readable_t).

#### Fields

- `position_ellipsoid_95_xyz` — `ctypes.c_float * 3`
- `position_radius_95_xy` — `ctypes.c_float`
- `rotation_1sigma_rpy_deg` — `ctypes.c_float * 3`

#### Methods

`as_dict(self)`

### PoseAugmentationConfig

**Inherits from:** ctypes.Structure

Pose augmentation config (slamtec_aurora_sdk_pose_augmentation_config_t).

#### Fields

- `output_frequency` — `ctypes.c_int`
- `enable_smoothing` — `ctypes.c_int`
- `smoothing_factor` — `ctypes.c_float`

### TimeSyncOptions

**Inherits from:** ctypes.Structure

Time synchronization client options (slamtec_aurora_sdk_timesync_options_t).

#### Fields

- `synchronization_interval_ms` — `ctypes.c_uint32`
- `sample_window_size` — `ctypes.c_uint32`
- `outlier_threshold` — `ctypes.c_double`
- `min_samples_for_sync` — `ctypes.c_uint32`
- `timeout_ms` — `ctypes.c_uint32`
- `max_rtt_ms` — `ctypes.c_double`
- `initialize_timeout_ms` — `ctypes.c_uint32`

#### Methods

`as_dict(self)`

### TimeSyncQuality

**Inherits from:** ctypes.Structure

Time synchronization quality metrics (slamtec_aurora_sdk_timesync_quality_t).

#### Fields

- `rmse_ms` — `ctypes.c_double`
- `max_error_ms` — `ctypes.c_double`
- `scale` — `ctypes.c_double`
- `offset_ns` — `ctypes.c_double`
- `scale_std_dev` — `ctypes.c_double`
- `offset_std_dev_ns` — `ctypes.c_double`
- `sample_count` — `ctypes.c_uint32`
- `total_sync_count` — `ctypes.c_uint32`
- `failed_sync_count` — `ctypes.c_uint32`

#### Methods

`as_dict(self)`

### WallclockOffsetResult

**Inherits from:** ctypes.Structure

Wall clock offset query result (slamtec_aurora_sdk_wallclock_offset_result_t).

#### Fields

- `success` — `ctypes.c_int`
- `offset_ns` — `ctypes.c_int64`
- `rtt_ns` — `ctypes.c_double`
- `server_offset_ns` — `ctypes.c_int64`

### WallclockSyncResult

**Inherits from:** ctypes.Structure

Wall clock sync result (slamtec_aurora_sdk_wallclock_sync_result_t).

#### Fields

- `success` — `ctypes.c_int`
- `applied_offset_ns` — `ctypes.c_int64`
- `server_utc_ns` — `ctypes.c_uint64`

### WallclockAccuracyResult

**Inherits from:** ctypes.Structure

Wall clock sync accuracy result (slamtec_aurora_sdk_wallclock_accuracy_result_t).

#### Fields

- `success` — `ctypes.c_int`
- `offset_error_ns` — `ctypes.c_int64`
- `rtt_ns` — `ctypes.c_double`
- `server_utc_ns` — `ctypes.c_uint64`

### MapStorageSessionStatus

**Inherits from:** ctypes.Structure

Map storage session status structure (slamtec_aurora_sdk_mapstorage_session_status_t).

#### Fields

- `progress` — `ctypes.c_float`
- `flags` — `ctypes.c_int8`

#### Methods

`is_finished(self)`

Check if session finished successfully.

`is_working(self)`

Check if session is currently working.

`is_idle(self)`

Check if session is idle.

`is_failed(self)`

Check if session failed.

`is_aborted(self)`

Check if session was aborted.

`is_rejected(self)`

Check if session was rejected.

`is_timeout(self)`

Check if session timed out.

`get_status_string(self)`

Get human-readable status string.

### IMUData

**Inherits from:** ctypes.Structure

IMU data structure (slamtec_aurora_sdk_imu_data_t).

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `imu_id` — `ctypes.c_uint32`
- `acc` — `ctypes.c_double * 3`
- `gyro` — `ctypes.c_double * 3`

#### Methods

`get_timestamp_seconds(self)`

Get timestamp in seconds (floating point).

`get_acceleration(self)`

Get acceleration as a tuple (x, y, z) in g units.

`get_gyroscope(self)`

Get gyroscope data as a tuple (x, y, z) in degrees per second.

`to_dict(self)`

Convert IMU data to dictionary.

`to_numpy(self)`

Convert IMU data to numpy arrays (if available).

#### Special Methods

`__str__(self)`

String representation of IMU data.

### SDKListenerStruct

**Inherits from:** ctypes.Structure

Native listener structure (slamtec_aurora_sdk_listener_t).

#### Fields

- `user_data` — `ctypes.c_void_p`
- `on_raw_image_data` — `ImageDataCallback`
- `on_tracking_data` — `TrackingDataCallback`
- `on_pose_augmentation_result` — `PoseAugmentationResultCallback`
- `on_imu_data` — `IMUDataCallback`
- `on_mapping_flags` — `MappingFlagsCallback`
- `on_device_status` — `DeviceStatusCallback`
- `on_lidar_scan` — `LidarScanCallback`
- `on_camera_preview_image` — `CameraPreviewImageCallback`
- `on_connection_status` — `ConnectionStatusCallback`
- `on_depthcam_image_arrived` — `DepthcamImageArrivedCallback`
- `on_semantic_segmentation_image_arrived` — `SemanticSegmentationImageArrivedCallback`
- `on_pose_covariance` — `PoseCovarianceCallback`

### DeviceBasicInfoWrapper

Python wrapper for device basic information matching C++ RemoteDeviceBasicInfo.

This class wraps slamtec_aurora_sdk_device_basic_info_t and provides
capability checking methods matching the C++ SDK interface.

#### Properties

**device_name**

Get device name.

**device_model_string**

Get device model string (e.g., 'A1M1', 'A2M1-r1').

**firmware_version**

Get firmware version string.

**firmware_build_date**

Get firmware build date.

**firmware_build_time**

Get firmware build time.

**hardware_version**

Get hardware version string.

**serial_number**

Get device serial number.

**model_major**

Get model major version.

**model_sub**

Get model sub version.

**model_revision**

Get model revision.

**device_uptime_us**

Get device uptime in microseconds.

**timestamp_ns**

Get timestamp when this info was retrieved.

**hwfeature_bitmaps**

Get hardware feature bitmaps.

**sensing_feature_bitmaps**

Get sensing feature bitmaps.

**swfeature_bitmaps**

Get software feature bitmaps.

#### Methods

`from_c_struct(cls, c_struct, timestamp_ns=0)`

Create DeviceBasicInfo from C structure.

`isSupportDepthCamera(self)`

Check if depth camera is supported.

Returns:
    bool: True if depth camera is supported, False otherwise

`isSupportSemanticSegmentation(self)`

Check if semantic segmentation is supported.

Returns:
    bool: True if semantic segmentation is supported, False otherwise

`isSupportCameraPreviewStream(self)`

Check if camera preview stream is supported.

Returns:
    bool: True if camera preview stream is supported, False otherwise

`isSupportVSLAM(self)`

Check if VSLAM is supported.

Returns:
    bool: True if VSLAM is supported, False otherwise

`isSupportCoMap(self)`

Legacy flag. In SDK 2.2 this bit describes sparse VSLAM mapping only.

`isSupportLiDAR(self)`

Check if LiDAR is supported.

Returns:
    bool: True if LiDAR is supported, False otherwise

`isSupportIMU(self)`

Check if IMU is supported.

Returns:
    bool: True if IMU is supported, False otherwise

`isSupportStereoCamera(self)`

Legacy camera bit, also accepting devices advertising stereo depth.

`isSupportEnhancedImaging(self)`

Check if enhanced imaging is supported.

Returns:
    bool: True if enhanced imaging is supported, False otherwise

`isSupportPersistenceMap(self)`

Whether device-side map storage is advertised.

`isSupportDashCam(self)`

Whether on-device recording is advertised.

`isSupportHighResolutionCamera(self)`

Whether the camera supports the full-resolution stream.

#### Special Methods

`__init__(self, c_struct, timestamp_ns=0)`

Initialize from C structure.

### DeviceInfo

Legacy device info wrapper for backward compatibility.

#### Methods

`from_device_basic_info(cls, device_basic_info)`

Create legacy DeviceInfo from DeviceBasicInfo.

`from_c_struct(cls, c_struct, timestamp_ns=0)`

Create DeviceInfo from C structure (DeviceBasicInfo).

#### Special Methods

`__init__(self, device_name="", device_model_string="", firmware_version="", hardware_version="", serial_number="", model_major=0, model_sub=0, model_revision=0)`

### DeviceStatusDesc

**Inherits from:** ctypes.Structure

Device status descriptor (slamtec_aurora_sdk_device_status_desc_t).

#### Fields

- `status` — `ctypes.c_uint32`
- `timestamp_ns` — `ctypes.c_uint64`

### ImageFrame

Python wrapper for image frame data.

This class handles various image formats including regular images (grayscale, BGR, RGBA)
and depth data (float32 depth maps).

#### Methods

`from_c_desc(cls, desc, data=None)`

`from_depth_camera_struct(cls, frame_desc, frame_data)`

Create ImageFrame from depth camera C structures.

`from_point3d_struct(cls, frame_desc, frame_data)`

Create ImageFrame from point3d C structures.

`to_numpy_image(self, color_order="rgb")`

Convert regular image data to a NumPy array while honoring row stride.

Args:
    color_order (str): `gray`, `rgb`, `bgr`, or `rgba`

Returns:
    numpy.ndarray: Image array in the requested color order, or None if not applicable

`to_opencv_image(self)`

Convert image data to OpenCV-compatible numpy array.

Returns:
    numpy.ndarray: BGR image array ready for OpenCV, or None if no data

Note:
    Requires NumPy to be installed.

`has_image_data(self)`

Check if this frame contains actual image data.

`is_depth_frame(self)`

Check if this frame contains depth data.

`is_point3d_frame(self)`

Check if this frame contains point3d data.

`to_numpy_depth_map(self)`

Convert depth data to numpy array.

Returns:
    numpy.ndarray: 2D array of float32 depth values, or None if not depth data

`to_colorized_depth_map(self, colormap=None)`

Convert depth map to colorized visualization.

Args:
    colormap: OpenCV colormap (default: cv2.COLORMAP_JET)

Returns:
    numpy.ndarray: Colorized depth map as BGR image

`to_point3d_array(self)`

Convert point3d data to numpy array of 3D points.

Returns:
    numpy.ndarray: Nx3 array of (x, y, z) points, or None if not point3d data

`to_point_cloud_data(self)`

Convert point3d data to point cloud format.

Returns:
    tuple: (points_xyz, valid_mask) where points_xyz is shaped (height, width, 3)
           and valid_mask indicates which points are valid (non-zero)

#### Special Methods

`__init__(self, width, height, pixel_format, timestamp_ns, data=None, depth_scale=1.0, min_depth=0.0, max_depth=10.0, stride=0)`

### TrackingFrame

One tracking sample, including working_state and current_map_id at timestamp_ns.

#### Methods

`from_c_struct(cls, tracking_info, left_keypoints=None, right_keypoints=None, left_image_data=None, right_image_data=None)`

Create TrackingFrame from C structures.

`draw_keypoints_on_image(self, opencv_image, image_side='left', color=(0, 255, 0), radius=3)`

Draw keypoints on a provided OpenCV image.

Args:
    opencv_image (numpy.ndarray): OpenCV image to draw keypoints on
    image_side (str): 'left' or 'right' to specify which keypoints to use
    color (tuple): BGR color for keypoints (default: green)
    radius (int): Radius of keypoint circles

Returns:
    numpy.ndarray: Image with keypoints drawn (modifies input image)

Note:
    Requires opencv-python to be installed.

`draw_keypoints(self, image_side='left', color=(0, 255, 0), radius=3)`

Draw keypoints on the tracking frame's own image and return the result.

Args:
    image_side (str): 'left' or 'right' to specify which image to use
    color (tuple): BGR color for keypoints (default: green)
    radius (int): Radius of keypoint circles

Returns:
    numpy.ndarray: Image with keypoints drawn, or None if no image/keypoints

Note:
    Requires opencv-python and numpy to be installed.
    This method only works if the tracking frame has image data.

#### Special Methods

`__init__(self, left_image=None, right_image=None, left_keypoints=None, right_keypoints=None, pose=None, timestamp_ns=0, tracking_status=0, working_state=0, current_map_id=0)`

### ScanData

Python wrapper for LiDAR scan data.

#### Methods

`from_c_data(cls, header, points)`

#### Special Methods

`__init__(self, timestamp_ns, points=None, ranges=None, angles=None)`

### LidarScanData

Python wrapper for 2D LiDAR scan data.

#### Methods

`from_c_data(cls, scan_info, scan_points)`

Create LidarScanData from C structures.

`to_cartesian(self)`

Convert polar coordinates to cartesian (x, y) points.

`get_scan_count(self)`

Get the number of scan points.

`get_valid_points(self)`

Get only valid scan points (quality > 0).

#### Special Methods

`__init__(self, timestamp_ns=0, layer_id=0, binded_kf_id=0, dyaw=0.0, points=None)`

### GridMap2D

Python wrapper for 2D grid map data.

#### Methods

`get_cell_value(self, x, y)`

Get the value of a cell at grid coordinates (x, y).

`world_to_grid(self, world_x, world_y)`

Convert world coordinates to grid coordinates.

`grid_to_world(self, grid_x, grid_y)`

Convert grid coordinates to world coordinates.

`to_numpy(self)`

Convert grid data to numpy array (requires numpy).

#### Special Methods

`__init__(self, width=0, height=0, resolution=0.05, origin_x=0.0, origin_y=0.0, data=None)`

### GridMapGenerationOptions

**Inherits from:** ctypes.Structure

2D gridmap generation options structure (slamtec_aurora_sdk_2d_gridmap_generation_options_t).

#### Fields

- `resolution` — `ctypes.c_float`
- `width` — `ctypes.c_float`
- `height` — `ctypes.c_float`
- `origin_x` — `ctypes.c_float`
- `origin_y` — `ctypes.c_float`
- `height_range_specified` — `ctypes.c_int`
- `min_height` — `ctypes.c_float`
- `max_height` — `ctypes.c_float`

### GlobalMapDesc

**Inherits from:** ctypes.Structure

Global map description structure (slamtec_aurora_sdk_global_map_desc_t).

#### Fields

- `lastMPCountToFetch` — `ctypes.c_uint64`
- `lastKFCountToFetch` — `ctypes.c_uint64`
- `lastMapCountToFetch` — `ctypes.c_uint64`
- `lastMPRetrieved` — `ctypes.c_uint64`
- `lastKFRetrieved` — `ctypes.c_uint64`
- `totalMPCount` — `ctypes.c_uint64`
- `totalKFCount` — `ctypes.c_uint64`
- `totalMapCount` — `ctypes.c_uint64`
- `totalMPCountFetched` — `ctypes.c_uint64`
- `totalKFCountFetched` — `ctypes.c_uint64`
- `totalMapCountFetched` — `ctypes.c_uint64`
- `currentActiveMPCount` — `ctypes.c_uint64`
- `currentActiveKFCount` — `ctypes.c_uint64`
- `activeMapID` — `ctypes.c_uint32`
- `mappingFlags` — `ctypes.c_uint32`
- `slidingWindowStartKFId` — `ctypes.c_uint64`

### MapPointDesc

**Inherits from:** ctypes.Structure

Map point description structure (slamtec_aurora_sdk_map_point_desc_t).

#### Fields

- `id` — `ctypes.c_uint64`
- `map_id` — `ctypes.c_uint32`
- `_padding1` — `ctypes.c_uint32`
- `timestamp` — `ctypes.c_double`
- `position` — `Vector3`
- `flags` — `ctypes.c_uint32`
- `_padding2` — `ctypes.c_uint32`

### KeyframeDesc

**Inherits from:** ctypes.Structure

Keyframe description structure (slamtec_aurora_sdk_keyframe_desc_t).

#### Fields

- `id` — `ctypes.c_uint64`
- `parent_id` — `ctypes.c_uint64`
- `map_id` — `ctypes.c_uint32`
- `_padding1` — `ctypes.c_uint32`
- `timestamp` — `ctypes.c_double`
- `pose_se3` — `PoseSE3`
- `pose` — `Pose`
- `looped_frame_count` — `ctypes.c_size_t`
- `connected_frame_count` — `ctypes.c_size_t`
- `related_mp_count` — `ctypes.c_size_t`
- `flags` — `ctypes.c_uint32`
- `_padding2` — `ctypes.c_uint32`

### MapDesc

**Inherits from:** ctypes.Structure

Map description structure (slamtec_aurora_sdk_map_desc_t).

#### Fields

- `map_id` — `ctypes.c_uint32`
- `map_flags` — `ctypes.c_uint32`
- `keyframe_count` — `ctypes.c_uint64`
- `map_point_count` — `ctypes.c_uint64`
- `keyframe_id_start` — `ctypes.c_uint64`
- `keyframe_id_end` — `ctypes.c_uint64`
- `map_point_id_start` — `ctypes.c_uint64`
- `map_point_id_end` — `ctypes.c_uint64`

### MapDataVisitor

**Inherits from:** ctypes.Structure

Map data visitor structure (slamtec_aurora_sdk_map_data_visitor_t).

#### Fields

- `user_data` — `ctypes.c_void_p`
- `on_keyframe` — `KeyframeCallback`
- `on_map_point` — `MapPointCallback`
- `on_map_desc` — `MapDescCallback`

### GridMap2DDimension

**Inherits from:** ctypes.Structure

2D gridmap dimension structure (slamtec_aurora_sdk_2dmap_dimension_t).

#### Fields

- `min_x` — `ctypes.c_float`
- `min_y` — `ctypes.c_float`
- `max_x` — `ctypes.c_float`
- `max_y` — `ctypes.c_float`

### Rect

**Inherits from:** ctypes.Structure

Rectangle structure (slamtec_aurora_sdk_rect_t).

#### Fields

- `x` — `ctypes.c_float`
- `y` — `ctypes.c_float`
- `width` — `ctypes.c_float`
- `height` — `ctypes.c_float`

### GridMapGenerationOptions

**Inherits from:** ctypes.Structure

2D gridmap generation options (slamtec_aurora_sdk_2d_gridmap_generation_options_t).

#### Fields

- `resolution` — `ctypes.c_float`
- `map_canvas_width` — `ctypes.c_float`
- `map_canvas_height` — `ctypes.c_float`
- `active_map_only` — `ctypes.c_int`
- `height_range_specified` — `ctypes.c_int`
- `min_height` — `ctypes.c_float`
- `max_height` — `ctypes.c_float`

### GridMap2DFetchInfo

**Inherits from:** ctypes.Structure

2D gridmap fetch info (slamtec_aurora_sdk_2d_gridmap_fetch_info_t).

#### Fields

- `real_x` — `ctypes.c_float`
- `real_y` — `ctypes.c_float`
- `cell_width` — `ctypes.c_int`
- `cell_height` — `ctypes.c_int`

### FloorDetectionDesc

**Inherits from:** ctypes.Structure

Floor detection description (slamtec_aurora_sdk_floor_detection_desc_t).

#### Fields

- `floorID` — `ctypes.c_int`
- `typical_height` — `ctypes.c_float`
- `confidence` — `ctypes.c_float`

### FloorDetectionHistogramInfo

**Inherits from:** ctypes.Structure

Floor detection histogram info (slamtec_aurora_sdk_floor_detection_histogram_info_t).

#### Fields

- `bin_width` — `ctypes.c_float`
- `bin_height_start` — `ctypes.c_float`
- `bin_total_count` — `ctypes.c_int`

### LidarScanPoint

**Inherits from:** ctypes.Structure

LiDAR scan point structure (slamtec_aurora_sdk_lidar_scan_point_t).

#### Fields

- `dist` — `ctypes.c_float`
- `angle` — `ctypes.c_float`
- `quality` — `ctypes.c_uint8`

### LidarSinglelayerScanDataInfo

**Inherits from:** ctypes.Structure

LiDAR single layer scan data info (slamtec_aurora_sdk_lidar_singlelayer_scandata_info_t).

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `layer_id` — `ctypes.c_int32`
- `binded_kf_id` — `ctypes.c_uint64`
- `dyaw` — `ctypes.c_float`
- `scan_count` — `ctypes.c_uint32`

### GridMap2DDimension

**Inherits from:** ctypes.Structure

2D grid map dimension structure (slamtec_aurora_sdk_2dmap_dimension_t).

#### Fields

- `min_x` — `ctypes.c_float`
- `min_y` — `ctypes.c_float`
- `max_x` — `ctypes.c_float`
- `max_y` — `ctypes.c_float`

### GridMap2DGenerationOptions

**Inherits from:** ctypes.Structure

2D grid map generation options (slamtec_aurora_sdk_2d_gridmap_generation_options_t).

#### Fields

- `resolution` — `ctypes.c_float`
- `map_canvas_width` — `ctypes.c_float`
- `map_canvas_height` — `ctypes.c_float`
- `active_map_only` — `ctypes.c_int`
- `height_range_specified` — `ctypes.c_int`
- `min_height` — `ctypes.c_float`
- `max_height` — `ctypes.c_float`

### SingleCameraCalibration

**Inherits from:** ctypes.Structure

Single camera calibration structure (slamtec_aurora_sdk_single_camera_calibration_t).

#### Fields

- `len_type` — `ctypes.c_uint32`
- `color_mode` — `ctypes.c_uint32`
- `width` — `ctypes.c_int`
- `height` — `ctypes.c_int`
- `fps` — `ctypes.c_int`
- `intrinsics` — `ctypes.c_float * 4`
- `distortion` — `ctypes.c_float * 5`

### ExtCameraTransform

**Inherits from:** ctypes.Structure

External camera transform structure (slamtec_aurora_sdk_ext_camera_transform_t).

#### Fields

- `t_c2_c1` — `ctypes.c_float * 16`

### CameraCalibrationInfo

**Inherits from:** ctypes.Structure

Camera calibration info structure (slamtec_aurora_sdk_camera_calibration_t).

#### Fields

- `camera_type` — `ctypes.c_uint32`
- `camera_calibration` — `SingleCameraCalibration * 4`
- `ext_camera_transform` — `ExtCameraTransform * 4`

### TransformCalibrationInfo

**Inherits from:** ctypes.Structure

Transform calibration info structure (slamtec_aurora_sdk_transform_calibration_t).

#### Fields

- `t_base_cam` — `PoseSE3`
- `t_camera_imu` — `PoseSE3`

### SemanticSegmentationConfig

**Inherits from:** ctypes.Structure

Semantic segmentation configuration structure (slamtec_aurora_sdk_semantic_segmentation_config_info_t).

#### Fields

- `fps` — `ctypes.c_float`
- `frame_skip` — `ctypes.c_int`
- `image_width` — `ctypes.c_int`
- `image_height` — `ctypes.c_int`
- `support_alternative_model` — `ctypes.c_int`

### SemanticSegmentationLabelName

**Inherits from:** ctypes.Structure

Semantic segmentation label name structure.

#### Fields

- `name` — `ctypes.c_char * 64`

### SemanticSegmentationLabelInfo

**Inherits from:** ctypes.Structure

Semantic segmentation label information structure.

#### Fields

- `label_count` — `ctypes.c_size_t`
- `label_names` — `SemanticSegmentationLabelName * 256`

### EnhancedImagingFrameDesc

**Inherits from:** ctypes.Structure

Enhanced imaging frame descriptor (slamtec_aurora_sdk_enhanced_imaging_frame_desc_t).

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `image_desc` — `ImageDesc`

### EnhancedImagingFrameBuffer

**Inherits from:** ctypes.Structure

Enhanced imaging frame buffer (slamtec_aurora_sdk_enhanced_imaging_frame_buffer_t).

#### Fields

- `frame_data` — `ctypes.c_void_p`
- `frame_data_size` — `ctypes.c_size_t`

### DepthcamConfigInfo

**Inherits from:** ctypes.Structure

Depth camera configuration info (slamtec_aurora_sdk_depthcam_config_info_t).

#### Fields

- `fps` — `ctypes.c_float`
- `frame_skip` — `ctypes.c_int`
- `image_width` — `ctypes.c_int`
- `image_height` — `ctypes.c_int`
- `binded_cam_id` — `ctypes.c_int`
- `support_precision_mode` — `ctypes.c_int`
- `support_confidence_map` — `ctypes.c_int`
- `confidence_threshold` — `ctypes.c_int`

### IMUInfo

**Inherits from:** ctypes.Structure

IMU information structure (slamtec_aurora_sdk_imu_info_t).

#### Fields

- `valid` — `ctypes.c_int`
- `tcb` — `PoseSE3`
- `tc_imu` — `PoseSE3`
- `cov_noise` — `ctypes.c_double * 6`
- `cov_random_walk` — `ctypes.c_double * 6`

### PersistenceMapFileInfo

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_persistence_map_file_info_t.

#### Fields

- `filename` — `ctypes.c_char * 256`
- `size_bytes` — `ctypes.c_uint64`
- `modified_time` — `ctypes.c_int64`

### PersistenceMapOpResponse

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_persistence_map_op_response_t.

#### Fields

- `success` — `ctypes.c_int`
- `message` — `ctypes.c_char * 256`
- `filename` — `ctypes.c_char * 256`

### PersistenceMapAutoLoadOptions

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_persistence_map_auto_load_options_t.

#### Fields

- `flags` — `ctypes.c_uint32`
- `pose_mode` — `ctypes.c_int`
- `poi_name` — `ctypes.c_char * 64`
- `pose` — `PoseSE3`

### PersistenceMapStatus

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_persistence_map_status_t.

#### Fields

- `auto_load_enabled` — `ctypes.c_int`
- `auto_load_filename` — `ctypes.c_char * 256`
- `working_state` — `ctypes.c_int`
- `operation_state` — `ctypes.c_int`
- `last_op_result` — `ctypes.c_int`
- `last_op_type` — `ctypes.c_int`
- `last_op_progress` — `ctypes.c_int`
- `last_op_filename` — `ctypes.c_char * 256`
- `storage_path` — `ctypes.c_char * 512`
- `using_external_storage` — `ctypes.c_int`
- `storage_total_bytes` — `ctypes.c_uint64`
- `storage_free_bytes` — `ctypes.c_uint64`
- `auto_load_pose_mode` — `ctypes.c_int`
- `auto_load_poi_name` — `ctypes.c_char * 64`
- `auto_load_pose` — `PoseSE3`

### ResumeOptions

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_resume_options_t.

#### Fields

- `flags` — `ctypes.c_uint32`
- `recovery` — `ctypes.c_int`
- `pose` — `PoseSE3`
- `search_radius` — `ctypes.c_float`
- `max_candidates` — `ctypes.c_uint32`
- `map_id` — `ctypes.c_int32`

### ForcePoseRequest

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_force_pose_request_t.

#### Fields

- `flags` — `ctypes.c_uint32`
- `pose` — `PoseSE3`
- `search_radius` — `ctypes.c_float`
- `max_candidates` — `ctypes.c_uint32`
- `map_id` — `ctypes.c_int32`

### MapStorageLoadSessionOptions

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_mapstorage_load_session_options_t.

#### Fields

- `flags` — `ctypes.c_uint32`
- `resume_pose_twb` — `PoseSE3`

### MapStorageSaveSessionOptions

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_mapstorage_save_session_options_t.

#### Fields

- `flags` — `ctypes.c_uint32`

### MapStorageSessionOptions

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_mapstorage_session_options_t.

#### Fields

- `load` — `MapStorageLoadSessionOptions`
- `save` — `MapStorageSaveSessionOptions`

### TrackingStatusDesc

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_tracking_status_desc_t.

#### Fields

- `tracking_status` — `ctypes.c_uint32`
- `working_state` — `ctypes.c_uint32`
- `pose_recovery_status` — `ctypes.c_uint32`
- `current_map_id` — `ctypes.c_uint32`

### HighResTransform

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_highres_transform_t.

#### Fields

- `valid` — `ctypes.c_int`
- `force_scale` — `ctypes.c_int`
- `scale_x` — `ctypes.c_float`
- `scale_y` — `ctypes.c_float`
- `offset_x` — `ctypes.c_int`
- `offset_y` — `ctypes.c_int`
- `standard_width` — `ctypes.c_int`
- `standard_height` — `ctypes.c_int`
- `highres_width` — `ctypes.c_int`
- `highres_height` — `ctypes.c_int`

### StereoDepthCalibration

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_stereo_depth_calib_t.

#### Fields

- `disparity_width` — `ctypes.c_uint32`
- `disparity_height` — `ctypes.c_uint32`
- `max_disparity` — `ctypes.c_uint32`
- `matrix_r1` — `ctypes.c_double * 9`
- `matrix_p1` — `ctypes.c_double * 12`
- `matrix_q` — `ctypes.c_double * 16`

### SemanticSegmentationBoundingBox

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_semantic_segmentation_bounding_box_t.

#### Fields

- `class_id` — `ctypes.c_uint32`
- `confidence` — `ctypes.c_float`
- `x1` — `ctypes.c_float`
- `y1` — `ctypes.c_float`
- `x2` — `ctypes.c_float`
- `y2` — `ctypes.c_float`

### SemanticSegmentationBoundingBoxInfo

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_semantic_segmentation_bounding_box_info_t.

#### Fields

- `timestamp_ns` — `ctypes.c_uint64`
- `bounding_box_count` — `ctypes.c_size_t`
- `bounding_boxes` — `SemanticSegmentationBoundingBox * 256`

### POIInfo

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_poi_info_t.

#### Fields

- `poi_id` — `ctypes.c_uint64`
- `name` — `ctypes.c_char * POI_NAME_MAX_LEN`
- `pose` — `PoseSE3`
- `property` — `ctypes.c_int32`
- `map_id` — `ctypes.c_int64`
- `keyframe_id` — `ctypes.c_int64`
- `flags` — `ctypes.c_uint32`

### POISelector

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_poi_selector_t.

#### Fields

- `poi_id` — `ctypes.c_uint64`
- `name` — `ctypes.c_char * POI_NAME_MAX_LEN`

### POIUpdate

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_poi_update_t.

#### Fields

- `target` — `POISelector`
- `fields` — `ctypes.c_uint32`
- `name` — `ctypes.c_char * POI_NAME_MAX_LEN`
- `pose` — `PoseSE3`
- `property` — `ctypes.c_int32`

### POIItemResult

**Inherits from:** ctypes.Structure

Native slamtec_aurora_sdk_poi_item_result_t.

#### Fields

- `poi_id` — `ctypes.c_uint64`
- `status` — `ctypes.c_uint32`

## Constants

- **ERRORCODE_OK** = `0`
- **ERRORCODE_OP_FAILED** = `-1`
- **ERRORCODE_INVALID_ARGUMENT** = `-2`
- **ERRORCODE_NOT_SUPPORTED** = `-3`
- **ERRORCODE_NOT_IMPLEMENTED** = `-4`
- **ERRORCODE_TIMEOUT** = `-5`
- **ERRORCODE_IO_ERROR** = `-6`
- **ERRORCODE_NOT_READY** = `-7`
- **ERRORCODE_INSUFFICIENT_BUFFER** = `-8`
- **ENHANCED_IMAGE_TYPE_NONE** = `0`
- **ENHANCED_IMAGE_TYPE_DEPTH** = `1`
- **ENHANCED_IMAGE_TYPE_SEMANTIC_SEGMENTATION** = `2`
- **DEPTHCAM_FRAME_TYPE_DEPTH_MAP** = `0`
- **DEPTHCAM_FRAME_TYPE_POINT3D** = `1`
- **DATARECORDER_TYPE_NONE** = `0`
- **DATARECORDER_TYPE_RAW_DATASET** = `1`
- **DATARECORDER_TYPE_COLMAP_DATASET** = `2`
- **SESSION_FLAG_DEFAULT** = `0`
- **SESSION_FLAG_NO_PREVIEW_IMAGE_SUBSCRIPTION** = `1 << 0`
- **POWER_OP_REBOOT** = `0`
- **POWER_OP_SHUTDOWN** = `1`
- **POSE_AUGMENTATION_MODE_VISUAL_ONLY** = `0`
- **POSE_AUGMENTATION_MODE_IMU_VISION_MIXED** = `1`
- **POSE_OUTPUT_FREQ_HIGHEST_POSSIBLE** = `0`
- **POSE_OUTPUT_FREQ_50HZ** = `50`
- **POSE_OUTPUT_FREQ_100HZ** = `100`
- **POSE_OUTPUT_FREQ_200HZ** = `200`
- **TIMESYNC_DEFAULT_PORT** = `9527`
- **TIMESYNC_DOMAIN_STEADY_CLOCK** = `0`
- **TIMESYNC_DOMAIN_WALL_CLOCK** = `1`
- **DASHCAM_STATE_UNKNOWN** = `0`
- **DASHCAM_STATE_INITIALIZING** = `1`
- **DASHCAM_STATE_READY** = `2`
- **DASHCAM_STATE_RECORDING** = `3`
- **DASHCAM_STATE_ERROR_INIT** = `4`
- **DASHCAM_STATE_ERROR_STORAGE_FULL** = `5`
- **DASHCAM_STATE_ERROR_WRITE_FAILED** = `6`
- **CONNECTION_STATUS_LOST** = `0`
- **CONNECTION_STATUS_RESTORED** = `1`
- **CONNECTION_STATUS_DEVICE_CONFIG_CHANGED** = `2`
- **DEVICE_STATUS_INITED** = `0`
- **DEVICE_STATUS_INIT_FAILED** = `1`
- **DEVICE_STATUS_LOOP_CLOSURE** = `2`
- **DEVICE_STATUS_OPTIMIZATION_COMPLETED** = `3`
- **DEVICE_STATUS_TRACKING_LOST** = `4`
- **DEVICE_STATUS_TRACKING_RECOVERED** = `5`
- **DEVICE_STATUS_MAP_UPDATED** = `6`
- **DEVICE_STATUS_MAP_CLEARED** = `7`
- **DEVICE_STATUS_MAP_SWITCHED** = `8`
- **DEVICE_STATUS_MAP_LOADING_STARTED** = `9`
- **DEVICE_STATUS_MAP_SAVING_STARTED** = `10`
- **DEVICE_STATUS_MAP_LOADING_COMPLETED** = `11`
- **DEVICE_STATUS_MAP_SAVING_COMPLETED** = `12`
- **DEVICE_STATUS_RELOCALIZATION_SUCCESS** = `13`
- **DEVICE_STATUS_RELOCALIZATION_FAILED** = `14`
- **DEVICE_STATUS_RELOCALIZATION_CANCELLED** = `15`
- **DEVICE_STATUS_RELOCALIZATION_STARTED** = `16`
- **DEVICE_RELOCALIZATION_STATUS_NONE** = `0`
- **DEVICE_RELOCALIZATION_STATUS_IN_PROGRESS** = `1`
- **DEVICE_RELOCALIZATION_STATUS_SUCCEED** = `2`
- **DEVICE_RELOCALIZATION_STATUS_FAILED** = `3`
- **SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_LIDAR** = `1 << 0`
- **SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_IMU** = `1 << 4`
- **SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_STEREO_CAMERA** = `1 << 2`
- **SLAMTEC_AURORA_SDK_SENSING_FEATURE_BIT_VSLAM** = `1 << 0`
- **SLAMTEC_AURORA_SDK_SENSING_FEATURE_BIT_COMAP** = `1 << 1`
- **SLAMTEC_AURORA_SDK_SENSING_FEATURE_BIT_STEREO_DENSE_DISPARITY** = `1 << 16`
- **SLAMTEC_AURORA_SDK_SENSING_FEATURE_BIT_SEMANTIC_SEGMENTATION** = `1 << 17`
- **SLAMTEC_AURORA_SDK_SW_FEATURE_BIT_CAMERA_PREVIEW_STREAM** = `1 << 0`
- **SLAMTEC_AURORA_SDK_SW_FEATURE_BIT_ENHANCED_IMAGING** = `1 << 1`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_TYPE_UPLOAD** = `0`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_TYPE_DOWNLOAD** = `1`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_FINISHED** = `2`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_WORKING** = `1`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_IDLE** = `0`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_FAILED** = `-1`
- **SLAMTEC_AURORA_SDK_KEYFRAME_FLAG_NONE** = `0`
- **SLAMTEC_AURORA_SDK_KEYFRAME_FLAG_BAD** = `1 << 0`
- **SLAMTEC_AURORA_SDK_KEYFRAME_FLAG_FIXED** = `1 << 1`
- **SLAMTEC_AURORA_SDK_MAP_FETCH_FLAG_ALL** = `0xFFFFFFFF`
- **SLAMTEC_AURORA_SDK_KF_FETCH_FLAG_ALL** = `0xFFFFFFFF`
- **SLAMTEC_AURORA_SDK_MP_FETCH_FLAG_ALL** = `0xFFFFFFFF`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_ABORTED** = `-2`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_REJECTED** = `-3`
- **SLAMTEC_AURORA_SDK_MAPSTORAGE_SESSION_STATUS_TIMEOUT** = `-4`
- **SLAMTEC_AURORA_SDK_KEYFRAME_FETCH_FLAG_NONE** = `0`
- **SLAMTEC_AURORA_SDK_KEYFRAME_FETCH_FLAG_RELATED_MP** = `1 << 0`
- **SLAMTEC_AURORA_SDK_MAP_POINT_FETCH_FLAG_NONE** = `0`
- **PERSISTENCE_MAP_STATE_UNKNOWN** = `0`
- **PERSISTENCE_MAP_STATE_INITIALIZING** = `1`
- **PERSISTENCE_MAP_STATE_READY** = `2`
- **PERSISTENCE_MAP_STATE_BUSY** = `3`
- **PERSISTENCE_MAP_STATE_ERROR_STORAGE** = `4`
- **PERSISTENCE_MAP_STATE_ERROR_IO** = `5`
- **PERSISTENCE_MAP_STATE_ERROR_INIT** = `6`
- **PERSISTENCE_MAP_OP_IDLE** = `0`
- **PERSISTENCE_MAP_OP_SAVING** = `1`
- **PERSISTENCE_MAP_OP_LOADING** = `2`
- **PERSISTENCE_MAP_OP_DELETING** = `3`
- **PERSISTENCE_MAP_OP_RENAMING** = `4`
- **PERSISTENCE_MAP_RESULT_NONE** = `0`
- **PERSISTENCE_MAP_RESULT_SUCCESS** = `1`
- **PERSISTENCE_MAP_RESULT_FAILED** = `2`
- **PERSISTENCE_MAP_RESULT_ABORTED** = `3`
- **MAP_AUTO_LOAD_POSE_MODE_NONE** = `0`
- **MAP_AUTO_LOAD_POSE_MODE_POI** = `1`
- **MAP_AUTO_LOAD_POSE_MODE_POSE** = `2`
- **RESUME_RECOVERY_LAST_POSE** = `0`
- **RESUME_RECOVERY_FORCE_POSE** = `1`
- **RESUME_RECOVERY_RELOCALIZE** = `2`
- **RESUME_OPTION_NONE** = `0`
- **RESUME_OPTION_HAS_POSE** = `0x1 << 0`
- **MAPSTORAGE_SESSION_OPTION_NONE** = `0`
- **MAPSTORAGE_SESSION_OPTION_PAUSE_DURING_LOADING** = `0x1 << 0`
- **MAPSTORAGE_SESSION_OPTION_HAS_RESUME_POSE** = `0x1 << 1`
- **MAPPING_FLAG_NONE** = `0`
- **MAPPING_FLAG_LOC_MODE** = `0x1 << 0`
- **MAPPING_FLAG_LC_DISABLED** = `0x1 << 2`
- **MAPPING_FLAG_GBA_RUNNING** = `0x1 << 3`
- **MAPPING_FLAG_LOCALIZATION_FROZEN** = `0x1 << 5`
- **MAPPING_FLAG_LOCALIZATION_RESUMING** = `0x1 << 6`
- **MAPPING_FLAG_LOCALIZATION_FREEZING** = `0x1 << 7`
- **MAPPING_FLAG_LOSTED** = `0x1 << 16`
- **MAPPING_FLAG_STORAGE_IN_PROGRESS** = `0x1 << 17`
- **POSE_RECOVERY_STATUS_NONE** = `0`
- **POSE_RECOVERY_STATUS_IN_PROGRESS** = `1`
- **POSE_RECOVERY_STATUS_SUCCEED** = `2`
- **POSE_RECOVERY_STATUS_FAILED** = `3`
- **POSE_UPDATE_POLICY_ALWAYS** = `0`
- **POSE_UPDATE_POLICY_ON_TRACK_ONLY** = `1`
- **WORKING_STATE_TRACKING_LOST** = `0`
- **WORKING_STATE_ON_TRACK** = `1`
- **WORKING_STATE_RECOVERING** = `2`
- **WORKING_STATE_TRACKING_PAUSED** = `3`
- **POI_FLAG_NONE** = `0`
- **POI_FLAG_POSE_STALE** = `0x1 << 0`
- **POI_FIELD_NAME** = `0x1 << 0`
- **POI_FIELD_POSE** = `0x1 << 1`
- **POI_FIELD_PROPERTY** = `0x1 << 2`
- **POI_STATUS_OK** = `0`
- **POI_STATUS_NOT_FOUND** = `1`
- **POI_STATUS_NAME_ALREADY_EXISTS** = `2`
- **POI_STATUS_NO_ANCHOR_KEYFRAME** = `3`
- **POI_STATUS_MAP_SAVING** = `4`
- **POI_STATUS_INVALID_REQUEST** = `5`
- **POI_STATUS_NOT_READY** = `6`
- **POI_STATUS_INTERNAL_ERROR** = `7`
- **POI_STATUS_POSE_UNAVAILABLE** = `8`
- **POI_STATUS_TIMEOUT** = `9`
- **POI_STATUS_NOT_CONNECTED** = `10`
- **POI_STATUS_NOT_SUPPORTED** = `11`
- **POI_STATUS_FAILED** = `12`
- **POI_MONITOR_EVENT_UPDATED** = `0`
- **POI_MONITOR_EVENT_REMOVED** = `1`
- **POI_NAME_MAX_LEN** = `64`
- **ENHANCED_IMAGE_TYPE_DEPTH_CONFIDENCE** = `3`
- **ERRORCODE_NOT_FOUND** = `-9`
- **ERRORCODE_ALREADY_EXIST** = `-10`
- **DEVICE_STATUS_TRACKING_ON_TRACKED_MAP** = `17`
- **DEVICE_STATUS_MAPPING_MODE_ENTERED** = `18`
- **DEVICE_STATUS_LOCALIZATION_MODE_ENTERED** = `19`
- **DEVICE_STATUS_POI_UPDATED** = `20`
- **DEVICE_STATUS_CONFIGURATION_OPTIMIZED** = `21`
- **SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_CAMERA_HIGH_RESOLUTION** = `1 << 18`
- **SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_CAMERA_COLOR_MODE** = `1 << 17`
- **SLAMTEC_AURORA_SDK_SW_FEATURE_BIT_PERSISTENCE_MAP** = `1 << 19`
- **SLAMTEC_AURORA_SDK_SW_FEATURE_BIT_DASHCAM** = `1 << 20`
