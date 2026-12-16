# data_provider

Aurora SDK DataProvider component.

Handles data retrieval operations including pose, images, tracking data, and sensor data.

## Import

```python
from slamtec_aurora_sdk import data_provider
```

## Classes

### DataProvider

DataProvider component for Aurora SDK.

Responsible for:
- Pose data retrieval (current pose, pose history)
- Camera image data (preview, tracking frames)
- LiDAR scan data
- IMU sensor data
- Tracking and mapping data

#### Methods

`get_current_pose(self, use_se3=True)`

Get current device pose with timestamp.

Args:
    use_se3: If True, return SE3 format (position + quaternion),
            if False, return Euler format (position + euler angles)

Returns:
    Tuple of (position, rotation, timestamp_ns)
    - position: (x, y, z) tuple in meters
    - rotation: (qx, qy, qz, qw) if use_se3, (roll, pitch, yaw) otherwise
    - timestamp_ns: timestamp in nanoseconds

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to get pose

`get_camera_preview(self, timestamp_ns=0, allow_nearest_frame=True)`

Get camera preview frames.

Args:
    timestamp_ns (int): Timestamp in nanoseconds (0 for latest frame)
    allow_nearest_frame (bool): Allow nearest frame if exact timestamp not available

Returns:
    Tuple of (left_frame, right_frame) ImageFrame objects

Raises:
    ConnectionError: If not connected to a device
    DataNotReadyError: If camera data is not ready
    AuroraSDKError: If failed to get camera preview

`get_tracking_frame(self)`

Get tracking frame data with keypoints and images.

Returns:
    TrackingFrame object containing images, keypoints, pose, and tracking status

Raises:
    ConnectionError: If not connected to a device
    DataNotReadyError: If tracking data is not ready
    AuroraSDKError: If failed to get tracking data

`get_recent_lidar_scan(self, max_points=8192)`

Get recent LiDAR scan data.

Args:
    max_points: Maximum number of scan points to retrieve

Returns:
    LidarScanData object containing scan points and metadata, or None if not available

Raises:
    ConnectionError: If not connected to a device
    DataNotReadyError: If LiDAR data is not ready
    AuroraSDKError: If failed to get scan data

`get_imu_data(self)`

Get IMU sensor data.

Returns:
    List of IMUData objects containing accelerometer and gyroscope data

Raises:
    ConnectionError: If not connected to a device
    DataNotReadyError: If IMU data is not ready
    AuroraSDKError: If failed to get IMU data

`peek_imu_data(self, max_count=100)`

Peek at cached IMU data from the device.

This method retrieves IMU data that has been cached by the SDK.
It's non-blocking and returns immediately with available data.
The C++ SDK returns immediately with the actual count of samples retrieved,
regardless of whether the max_count is reached.

Args:
    max_count (int): Maximum number of IMU samples to retrieve (default: 100)

Returns:
    List of IMUData objects containing accelerometer and gyroscope data

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to get IMU data

`get_map_data(self, map_ids=None, fetch_kf=True, fetch_mp=True, fetch_mapinfo=False, kf_fetch_flags=None, mp_fetch_flags=None)`

Get visual map data including map points and keyframes.

Args:
    map_ids: Optional list/tuple of map IDs to fetch.
            - None (default): fetches only the active map
            - Empty list []: fetches all maps
            - List of IDs: fetches specific maps
    fetch_kf: Whether to fetch keyframes (default: True)
    fetch_mp: Whether to fetch map points (default: True)
    fetch_mapinfo: Whether to fetch map info (default: False)
    kf_fetch_flags: Keyframe fetch flags (default: None, uses FETCH_ALL)
    mp_fetch_flags: Map point fetch flags (default: None, uses FETCH_ALL)

Returns:
    dict: Dictionary containing 'map_points', 'keyframes', 'loop_closures', and 'map_info'.
          Each map point contains: {'position': (x,y,z), 'id': int, 'map_id': int, 'timestamp': float}
          Each keyframe contains: {'position': (x,y,z), 'rotation': (qx,qy,qz,qw), 'id': int, 'map_id': int, 'timestamp': float, 'fixed': bool}
          Loop closures are tuples: [(from_keyframe_id, to_keyframe_id), ...]
          Map info is a dict keyed by map_id containing: {'id': int, 'point_count': int, 'keyframe_count': int, 'connection_count': int}

Raises:
    ConnectionError: If not connected to a device
    DataNotReadyError: If map data is not ready
    AuroraSDKError: If failed to get map data

`peek_recent_lidar_scan_raw(self)`

Get the most recent LiDAR scan data in raw format.

Returns:
    tuple: (scan_info, scan_points) or None if not available

`get_global_mapping_info(self)`

Get global mapping information from the device.

This exposes the complete slamtec_aurora_sdk_global_map_desc_t structure
with all available fields for map status monitoring and processing.

Returns:
    dict: Complete global mapping information with all fields:
        - lastMPCountToFetch: Last map point count to fetch
        - lastKFCountToFetch: Last keyframe count to fetch
        - lastMapCountToFetch: Last map count to fetch
        - lastMPRetrieved: Last map point retrieved
        - lastKFRetrieved: Last keyframe retrieved
        - totalMPCount: Total map point count
        - total_kf_count: Total keyframe count
        - totalMapCount: Total map count
        - totalMPCountFetched: Total map points fetched
        - total_kf_count_fetched: Total keyframes fetched
        - totalMapCountFetched: Total maps fetched
        - currentActiveMPCount: Current active map point count
        - currentActiveKFCount: Current active keyframe count
        - active_map_id: Active map ID
        - mappingFlags: Mapping flags
        - slidingWindowStartKFId: Sliding window start keyframe ID

`get_camera_calibration(self)`

Get camera calibration parameters from the device.

Returns:
    CameraCalibrationInfo: Camera calibration data including intrinsic and extrinsic parameters

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve calibration data

`get_transform_calibration(self)`

Get transform calibration parameters from the device.

Returns:
    TransformCalibrationInfo: Transform calibration data including camera-to-LiDAR transforms

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve transform calibration data

`get_last_device_basic_info(self)`

Get the last device basic information.

Returns:
    DeviceBasicInfoWrapper: Device basic information wrapper with capability checking methods

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve device basic info

`get_device_info(self)`

Get device information (legacy compatibility method).

Returns:
    DeviceInfo: Legacy device info for backward compatibility

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve device info

`get_last_device_status(self)`

Get the last device status information.

Returns:
    Tuple of (DeviceStatus, timestamp_ns): Device status and timestamp

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve device status

`get_relocalization_status(self)`

Get relocalization status information.

Returns:
    tuple: `(status, timestamp_ns)` for the latest relocalization status enum

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve relocalization status

`get_mapping_flags(self)`

Get current mapping flags.

Returns:
    int: Current mapping flags as bitmask

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve mapping flags

`get_recent_pose_covariance(self)`

Get the latest pose covariance estimate.

Returns:
    tuple: `(covariance, timestamp_ns)` where covariance is a PoseCovariance object

`start_pose_augmentation(self, mode, config=None)`

Start pose augmentation for high-frequency pose output.

Args:
    mode: Pose augmentation mode enum
    config: Optional PoseAugmentationConfig. Defaults to 200Hz, no smoothing.

`stop_pose_augmentation(self)`

Stop pose augmentation.

`get_pose_augmentation_mode(self)`

Get the current pose augmentation mode.

`get_pose_augmentation_config(self)`

Get the current pose augmentation configuration.

`get_augmented_pose(self)`

Get the current augmented pose.

Returns:
    tuple: `(position, quaternion, timestamp_ns)`

`get_imu_info(self)`

Get IMU information.

Returns:
    IMUInfo: IMU configuration and capabilities

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve IMU info

`get_all_map_info(self, max_count=32)`

Get information about all maps.

Args:
    max_count (int): Maximum number of maps to retrieve (default: 32)

Returns:
    list: List of MapDesc objects containing map information

Raises:
    ConnectionError: If not connected to a device
    AuroraSDKError: If failed to retrieve map info

`peek_history_pose(self, timestamp_ns, allow_interpolation=False, max_time_diff_ns=1000000000)`

Peek historical pose at specific timestamp.

This function retrieves pose data from the device's pose history buffer at the specified
timestamp. The timestamp must be a valid sensor timestamp from actual sensor data
(e.g., from depth camera frames, IMU data, etc.). Using timestamp_ns=0 or system time
will not work reliably.

Args:
    timestamp_ns (int): REQUIRED valid sensor timestamp in nanoseconds. Must be an actual
                       timestamp from sensor data (e.g., depth_frame.timestamp_ns).
                       Do not use 0 or system time - these will not work.
    allow_interpolation (bool): Allow pose interpolation if exact timestamp not found.
                              Set to False for exact timestamp matching (default: False)
    max_time_diff_ns (int): Maximum time difference in nanoseconds for matching
                           (default: 1 second)

Returns:
    PoseSE3: Historical pose data containing position and quaternion

Raises:
    ConnectionError: If not connected to a device
    DataNotReadyError: If historical pose data is not ready for the given timestamp
    AuroraSDKError: If failed to retrieve historical pose

Example:
    # Get a depth frame first to obtain a valid timestamp
    depth_frame = sdk.enhanced_imaging.peek_depth_camera_frame(...)
    if depth_frame:
        # Use the depth frame's timestamp to get corresponding pose
        pose = sdk.data_provider.peek_history_pose(
            timestamp_ns=depth_frame.timestamp_ns,
            allow_interpolation=False
        )

`get_stereo_depth_calibration(self)`

Return rectified disparity dimensions, max disparity and row-major R1/P1/Q matrices.

`set_pose_update_policy(self, policy)`

Select POSE_UPDATE_POLICY_ALWAYS or POSE_UPDATE_POLICY_ON_TRACK_ONLY for this SDK.

`get_pose_update_policy(self)`

Read this SDK session's pose update policy.

`get_camera_fullres_image(self, timestamp_ns=0, allow_nearest_frame=True)`

Return a pair of full-resolution ImageFrame objects after subscribing.

A zero timestamp requests the latest pair. A missing eye returns None.
Raises DataNotReadyError when the SDK has no matching frame.

`get_highres_transform(self)`

Return the calibrated preview-to-full-resolution scale, offsets and dimensions.

`transform_keypoints_to_fullres(self, keypoints, fullres_width, fullres_height)`

Map a sequence of preview Keypoint objects to the full image, preserving flags.

`scale_fullres_image_to_standard(self, image)`

Crop and resize an 8-bit full-resolution ImageFrame using the device transform.

#### Special Methods

`__init__(self, controller, c_bindings=None)`

Initialize DataProvider component.

Args:
    controller: Controller component instance
    c_bindings: Optional C bindings instance
