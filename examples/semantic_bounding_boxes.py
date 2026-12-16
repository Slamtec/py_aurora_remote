#!/usr/bin/env python3
"""Read a semantic segmentation image and its matching detection boxes."""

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
        if not info.isSupportSemanticSegmentation():
            print("Semantic segmentation is not supported")
            return

        imaging = sdk.enhanced_imaging
        with temporary_image_streams(sdk.controller, aurora.ENHANCED_IMAGE_TYPE_SEMANTIC_SEGMENTATION):
            deadline = time.monotonic() + args.timeout
            while True:
                mask, boxes = imaging.peek_semantic_segmentation_frame_with_bounding_boxes()
                if mask is not None:
                    break
                if time.monotonic() >= deadline:
                    raise TimeoutError("Timed out waiting for a segmentation image")
                time.sleep(0.05)

        print("Semantic mask:", mask.width, mask.height, "timestamp (ns):", mask.timestamp_ns)
        if not imaging.is_semantic_segmentation_bounding_box_supported():
            print("The current model does not support bounding boxes")
            return
        print("Bounding boxes:", len(boxes))
        for box in boxes:
            print("Class:", box.class_id, "confidence:", box.confidence,
                  "corners:", box.x1, box.y1, box.x2, box.y2)


if __name__ == "__main__":
    main()
