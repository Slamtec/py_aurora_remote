# /*
#  *  SLAMTEC Aurora
#  *  Copyright 2013 - 2025 SLAMTEC Co., Ltd.
#  *
#  *  http://www.slamtec.com
#  *
#  *  Aurora Remote SDK Python
#  *  File: python_bindings/slamtec_aurora_sdk/__init__.py
#  *
#  */
"""
SLAMTEC Aurora Remote SDK Python Bindings

This package provides Python bindings for the SLAMTEC Aurora Remote SDK,
enabling Python applications to communicate with Aurora devices and
retrieve pose, image, and map data.

Architecture:
- Component-based design following C++ SDK patterns
- Controller: Device connection and control
- DataProvider: Data retrieval operations  
- MapManager: VSLAM (3D mapping) operations
- LIDAR2DMapBuilder: CoMap (2D LIDAR mapping) operations
"""

# Component-based SDK with convenience methods
from .aurora_sdk import AuroraSDK

# Components (for advanced users who want direct access)
from .controller import Controller
from .data_provider import DataProvider
from .map_manager import MapManager
from .lidar_2d_map_builder import LIDAR2DMapBuilder
from .enhanced_imaging import EnhancedImaging
from .data_recorder import DataRecorder
from .persistent_config import ConfigData, PersistentConfigManager
from .transform_manager import TransformManager
from .persistence_map import PersistenceMapManager
from .poi import POIManager, POIError
from .camera_mask import CameraMaskManager
from .dashcam_recorder import DashcamRecorderManager, DashcamStorageInfo
from .listener import SDKListener
from .timesync import TimeSyncClient

# Data types and exceptions
from .data_types import *
from .exceptions import *

__version__ = "2.2.0"
__author__ = "SLAMTEC Co., Ltd."

__all__ = [
    # Main SDK class
    'AuroraSDK',           # Component-based SDK with convenience methods

    # Components (for advanced usage)
    'Controller',
    'DataProvider',
    'MapManager',
    'LIDAR2DMapBuilder',
    'EnhancedImaging',
    'DataRecorder',
    'PersistentConfigManager',
    'PersistenceMapManager',
    'POIManager',
    'POIError',
    'Keypoint',
    'TransformManager',
    'CameraMaskManager',
    'DashcamRecorderManager',
    'TimeSyncClient',
    'SDKListener',
    'ConfigData',
    'DashcamStorageInfo',

    # Exceptions
    'AuroraSDKError',
    'ConnectionError',
    'DataNotReadyError',
    
    # Data types
    'Pose',
    'PoseSE3',
    'PoseCovariance',
    'PoseCovarianceReadable',
    'PoseAugmentationConfig',
    'DeviceInfo',
    'ImageFrame',
    'TrackingFrame',
    'ScanData',
    'DashcamStatus',
    'DashcamStorageStatus',
    'DashcamSessionInfo',
    'TimeSyncOptions',
    'TimeSyncQuality',
    'WallclockOffsetResult',
    'WallclockSyncResult',
    'WallclockAccuracyResult',
    
    # Enhanced Imaging data types (SDK 2.0)
    'SemanticSegmentationFrame',
    'CameraCalibrationInfo',
    'TransformCalibrationInfo',
    
    # Enhanced Image Type Constants
    'ENHANCED_IMAGE_TYPE_DEPTH',
    'ENHANCED_IMAGE_TYPE_SEMANTIC_SEGMENTATION',
    
    # Depth Camera Frame Type Constants
    'DEPTHCAM_FRAME_TYPE_DEPTH_MAP',
    'DEPTHCAM_FRAME_TYPE_POINT3D',
    
    # Device capability checking (SDK 2.0)
    'DeviceBasicInfo',

    # Session configuration
    'SESSION_FLAG_DEFAULT',
    'SESSION_FLAG_NO_PREVIEW_IMAGE_SUBSCRIPTION',

    # Pose augmentation
    'POSE_AUGMENTATION_MODE_VISUAL_ONLY',
    'POSE_AUGMENTATION_MODE_IMU_VISION_MIXED',
    'POSE_OUTPUT_FREQ_HIGHEST_POSSIBLE',
    'POSE_OUTPUT_FREQ_50HZ',
    'POSE_OUTPUT_FREQ_100HZ',
    'POSE_OUTPUT_FREQ_200HZ',

    # SDK 2.2
    'PersistenceMapFileInfo',
    'PersistenceMapOpResponse',
    'PersistenceMapAutoLoadOptions',
    'PersistenceMapStatus',
    'ResumeOptions',
    'ForcePoseRequest',
    'MapStorageLoadSessionOptions',
    'MapStorageSaveSessionOptions',
    'MapStorageSessionOptions',
    'TrackingStatusDesc',
    'HighResTransform',
    'StereoDepthCalibration',
    'SemanticSegmentationBoundingBox',
    'SemanticSegmentationBoundingBoxInfo',
    'POIInfo',
    'POISelector',
    'POIUpdate',
    'POIItemResult',
    'PERSISTENCE_MAP_STATE_UNKNOWN',
    'PERSISTENCE_MAP_STATE_INITIALIZING',
    'PERSISTENCE_MAP_STATE_READY',
    'PERSISTENCE_MAP_STATE_BUSY',
    'PERSISTENCE_MAP_STATE_ERROR_STORAGE',
    'PERSISTENCE_MAP_STATE_ERROR_IO',
    'PERSISTENCE_MAP_STATE_ERROR_INIT',
    'PERSISTENCE_MAP_OP_IDLE',
    'PERSISTENCE_MAP_OP_SAVING',
    'PERSISTENCE_MAP_OP_LOADING',
    'PERSISTENCE_MAP_OP_DELETING',
    'PERSISTENCE_MAP_OP_RENAMING',
    'PERSISTENCE_MAP_RESULT_NONE',
    'PERSISTENCE_MAP_RESULT_SUCCESS',
    'PERSISTENCE_MAP_RESULT_FAILED',
    'PERSISTENCE_MAP_RESULT_ABORTED',
    'MAP_AUTO_LOAD_POSE_MODE_NONE',
    'MAP_AUTO_LOAD_POSE_MODE_POI',
    'MAP_AUTO_LOAD_POSE_MODE_POSE',
    'RESUME_RECOVERY_LAST_POSE',
    'RESUME_RECOVERY_FORCE_POSE',
    'RESUME_RECOVERY_RELOCALIZE',
    'RESUME_OPTION_NONE',
    'RESUME_OPTION_HAS_POSE',
    'MAPSTORAGE_SESSION_OPTION_NONE',
    'MAPSTORAGE_SESSION_OPTION_PAUSE_DURING_LOADING',
    'MAPSTORAGE_SESSION_OPTION_HAS_RESUME_POSE',
    'MAPPING_FLAG_NONE',
    'MAPPING_FLAG_LOC_MODE',
    'MAPPING_FLAG_LC_DISABLED',
    'MAPPING_FLAG_GBA_RUNNING',
    'MAPPING_FLAG_LOCALIZATION_FROZEN',
    'MAPPING_FLAG_LOCALIZATION_RESUMING',
    'MAPPING_FLAG_LOCALIZATION_FREEZING',
    'MAPPING_FLAG_LOSTED',
    'MAPPING_FLAG_STORAGE_IN_PROGRESS',
    'POSE_RECOVERY_STATUS_NONE',
    'POSE_RECOVERY_STATUS_IN_PROGRESS',
    'POSE_RECOVERY_STATUS_SUCCEED',
    'POSE_RECOVERY_STATUS_FAILED',
    'POSE_UPDATE_POLICY_ALWAYS',
    'POSE_UPDATE_POLICY_ON_TRACK_ONLY',
    'WORKING_STATE_TRACKING_LOST',
    'WORKING_STATE_ON_TRACK',
    'WORKING_STATE_RECOVERING',
    'WORKING_STATE_TRACKING_PAUSED',
    'POI_FLAG_NONE',
    'POI_FLAG_POSE_STALE',
    'POI_FIELD_NAME',
    'POI_FIELD_POSE',
    'POI_FIELD_PROPERTY',
    'POI_STATUS_OK',
    'POI_STATUS_NOT_FOUND',
    'POI_STATUS_NAME_ALREADY_EXISTS',
    'POI_STATUS_NO_ANCHOR_KEYFRAME',
    'POI_STATUS_MAP_SAVING',
    'POI_STATUS_INVALID_REQUEST',
    'POI_STATUS_NOT_READY',
    'POI_STATUS_INTERNAL_ERROR',
    'POI_STATUS_POSE_UNAVAILABLE',
    'POI_STATUS_TIMEOUT',
    'POI_STATUS_NOT_CONNECTED',
    'POI_STATUS_NOT_SUPPORTED',
    'POI_STATUS_FAILED',
    'POI_MONITOR_EVENT_UPDATED',
    'POI_MONITOR_EVENT_REMOVED',
    'POI_NAME_MAX_LEN',
    'ENHANCED_IMAGE_TYPE_DEPTH_CONFIDENCE',
    'ERRORCODE_NOT_FOUND',
    'ERRORCODE_ALREADY_EXIST',
    'DEVICE_STATUS_TRACKING_ON_TRACKED_MAP',
    'DEVICE_STATUS_MAPPING_MODE_ENTERED',
    'DEVICE_STATUS_LOCALIZATION_MODE_ENTERED',
    'DEVICE_STATUS_POI_UPDATED',
    'DEVICE_STATUS_CONFIGURATION_OPTIMIZED',
    'SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_CAMERA_HIGH_RESOLUTION',
    'SLAMTEC_AURORA_SDK_HW_FEATURE_BIT_CAMERA_COLOR_MODE',
    'SLAMTEC_AURORA_SDK_SW_FEATURE_BIT_PERSISTENCE_MAP',
    'SLAMTEC_AURORA_SDK_SW_FEATURE_BIT_DASHCAM',

    # Power operations
    'POWER_OP_REBOOT',
    'POWER_OP_SHUTDOWN',

    # Time synchronization
    'TIMESYNC_DEFAULT_PORT',
    'TIMESYNC_DOMAIN_STEADY_CLOCK',
    'TIMESYNC_DOMAIN_WALL_CLOCK',
]
