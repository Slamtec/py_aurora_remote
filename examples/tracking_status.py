#!/usr/bin/env python3
"""Read the tracking state, active map ID and pose recovery status."""

import argparse

from _demo_common import connect_sdk, load_sdk_module

aurora = load_sdk_module()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", help="Aurora IP address (default: auto-discovery)")
    args = parser.parse_args()

    with aurora.AuroraSDK() as sdk:
        connect_sdk(sdk, args.device)
        status = sdk.controller.get_tracking_status()
        print("Tracking state:", status.working_state)
        print("Current map ID:", status.current_map_id)
        print("Pose recovery status:", status.pose_recovery_status)


if __name__ == "__main__":
    main()
