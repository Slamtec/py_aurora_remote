#!/usr/bin/env python3
"""Read the Python package, native SDK and device firmware versions."""

import argparse

from _demo_common import connect_sdk, load_sdk_module

aurora = load_sdk_module()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", help="Aurora IP address (default: auto-discovery)")
    args = parser.parse_args()

    with aurora.AuroraSDK() as sdk:
        connect_sdk(sdk, args.device)
        print("Python SDK:", aurora.__version__)
        print("Native SDK:", sdk.get_version_info()["version_string"])
        print("Device firmware:", sdk.get_device_info().firmware_version)


if __name__ == "__main__":
    main()
