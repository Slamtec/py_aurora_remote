#!/usr/bin/env python3
"""Read one depth image and its matching confidence map when available."""

import argparse
import time

from _demo_common import connect_sdk, load_sdk_module, temporary_image_streams

aurora = load_sdk_module()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", help="Aurora IP address (default: auto-discovery)")
    parser.add_argument("--timeout", type=float, default=5.0, help="image wait time in seconds")
    args = parser.parse_args()
    if not 0 < args.timeout < float("inf"):
        parser.error("--timeout must be positive and finite")

    with aurora.AuroraSDK() as sdk:
        connect_sdk(sdk, args.device)
        info = sdk.data_provider.get_last_device_basic_info()
        if not info.isSupportDepthCamera():
            print("Depth imaging is not supported")
            return

        imaging = sdk.enhanced_imaging
        streams = [aurora.ENHANCED_IMAGE_TYPE_DEPTH]
        has_confidence = imaging.is_depth_camera_confidence_map_supported()
        if has_confidence:
            streams.append(aurora.ENHANCED_IMAGE_TYPE_DEPTH_CONFIDENCE)

        with temporary_image_streams(sdk.controller, *streams):
            deadline = time.monotonic() + args.timeout
            while True:
                depth, confidence = imaging.peek_depth_camera_frame_with_confidence()
                if depth is not None and (confidence is not None or not has_confidence):
                    break
                if time.monotonic() >= deadline:
                    raise TimeoutError("Timed out waiting for depth and requested confidence data")
                time.sleep(0.05)

        print("Depth:", depth.width, depth.height, "timestamp (ns):", depth.timestamp_ns)
        if confidence is None:
            print("Confidence map is not supported")
        else:
            print("Confidence:", confidence.width, confidence.height,
                  "timestamp (ns):", confidence.timestamp_ns)


if __name__ == "__main__":
    main()
