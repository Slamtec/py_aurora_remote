#!/usr/bin/env python3
# /*
#  *  SLAMTEC Aurora
#  *  Copyright 2013 - 2025 SLAMTEC Co., Ltd.
#  *
#  *  http://www.slamtec.com
#  *
#  *  Aurora Remote SDK Python
#  *  File: tools/build_package.py
#  *
#  */
"""
Build script for SLAMTEC Aurora Python SDK packaging.

This script builds platform-specific wheel packages for the Aurora Python SDK.
Each platform gets its own wheel package to avoid user confusion.

Usage:
    python tools/build_package.py [--all-platforms] [--platforms PLATFORM...] [--clean] [--test]
"""

import os
import sys
import shutil
import subprocess
import argparse
import tempfile
from pathlib import Path


def get_project_root():
    """Get the project root directory."""
    return Path(__file__).resolve().parent.parent


def get_version():
    """Get version from cpp_sdk version.txt file."""
    version_file = get_project_root() / "cpp_sdk" / "aurora_remote_public" / "version.txt"
    if version_file.exists():
        with open(version_file, 'r') as f:
            lines = f.readlines()
            # Version is on the 4th line
            if len(lines) >= 4:
                version_line = lines[3].strip()
                # Extract version number (e.g., "2.0.0-alpha" -> "2.0.0a0")
                version = version_line.replace('-alpha', 'a0').replace('-beta', 'b0').replace('-rc', 'rc').replace('-rtm', '')
                return version
    return "1.0.0"  # fallback version


def get_supported_platforms():
    """Get list of supported platforms by checking available libraries."""
    cpp_lib_dir = get_project_root() / "cpp_sdk" / "aurora_remote_public" / "lib"
    platforms = []
    
    if not cpp_lib_dir.exists():
        return platforms
    
    for item in cpp_lib_dir.iterdir():
        if item.is_dir():
            platforms.append(item.name)
    
    return platforms


def clean_build_artifacts():
    """Clean previous build artifacts."""
    project_root = get_project_root()
    python_bindings_dir = project_root / "python_bindings"
    
    # Directories to clean
    dirs_to_clean = [
        python_bindings_dir / "build",
        python_bindings_dir / "dist", 
        python_bindings_dir / "slamtec_aurora_sdk.egg-info",
        python_bindings_dir / "slamtec_aurora_sdk" / "lib"  # Package lib directory
    ]
    
    # Clean directories
    for dir_path in dirs_to_clean:
        if dir_path.exists():
            print(f"Cleaning {dir_path}")
            shutil.rmtree(dir_path)
    
    # Clean .pyc files
    for pyc_file in python_bindings_dir.rglob("*.pyc"):
        pyc_file.unlink()
    
    # Clean __pycache__ directories
    for pycache_dir in python_bindings_dir.rglob("__pycache__"):
        shutil.rmtree(pycache_dir)


def build_package(target_platforms=None, clean=False):
    """Build wheel packages for specified platforms.
    
    Args:
        target_platforms: List of platforms to build for, or None for current platform only
        clean: Whether to clean build artifacts first
    """
    project_root = get_project_root()
    python_bindings_dir = project_root / "python_bindings"
    
    if clean:
        print("Cleaning previous build artifacts...")
        clean_build_artifacts()
    
    # Check required directories
    if not python_bindings_dir.exists():
        print(f"Error: python_bindings directory not found at {python_bindings_dir}")
        return False
    
    if not (project_root / "cpp_sdk" / "aurora_remote_public" / "lib").exists():
        print("Error: Native libraries not found. Please ensure cpp_sdk/aurora_remote_public/lib exists.")
        return False
    
    # If no target platforms specified, build for current platform
    if target_platforms is None:
        target_platforms = [None]  # None means current platform
    
    if not target_platforms:
        print("No target libraries found")
        return False

    for target in target_platforms:
        # Linux targets share a filename. Never reuse another architecture's build/lib.
        with tempfile.TemporaryDirectory(prefix="aurora-wheel-") as temp:
            stage = Path(temp)
            bindings = stage / "python_bindings"
            shutil.copytree(python_bindings_dir, bindings, ignore=shutil.ignore_patterns(
                "build", "dist", "*.egg-info", "__pycache__", "lib"))
            public = Path("cpp_sdk") / "aurora_remote_public"
            shutil.copytree(project_root / public / "lib", stage / public / "lib",
                            ignore=lambda path, names: [
                                name for name in names if target and Path(path).name == "lib"
                                and name != target])
            shutil.copy2(project_root / public / "version.txt", stage / public)
            cmd = [sys.executable, "setup.py", "bdist_wheel"]
            if target:
                cmd.append("--target-platform=" + target)
            try:
                subprocess.run(cmd, cwd=bindings, check=True)
            except subprocess.CalledProcessError as exc:
                print(f"Wheel build failed for {target or 'current platform'}: {exc}")
                return False

            wheels = list((bindings / "dist").glob("*.whl"))
            if len(wheels) != 1:
                print(f"Expected one wheel for {target or 'current platform'}")
                return False
            for dest in (project_root / "wheels", python_bindings_dir / "dist"):
                dest.mkdir(exist_ok=True)
                shutil.copy2(wheels[0], dest)
    return True


def host_wheel():
    """Pick the current interpreter's wheel even after an all-platform build."""
    import platform
    system = platform.system().lower()
    machine = platform.machine().lower()
    if system == "linux" and machine in ("amd64", "x86_64"):
        target = "linux_x86_64"
    elif system == "linux" and machine in ("arm64", "aarch64"):
        target = "linux_aarch64"
    elif system == "windows" and machine in ("amd64", "x86_64"):
        target = "win64"
    elif system == "darwin" and machine in ("arm64", "aarch64"):
        target = "macos_arm64"
    else:
        raise RuntimeError(f"Unsupported host: {system} {machine}")
    filename = f"slamtec_aurora_python_sdk_{target}-{get_version()}-py3-none-any.whl"
    path = get_project_root() / "wheels" / filename
    if not path.is_file():
        raise FileNotFoundError(f"Build a wheel for {target} first: {path}")
    return path


def test_package():
    """Install and load only the host wheel in a temporary environment."""
    try:
        wheel = host_wheel()
        with tempfile.TemporaryDirectory(prefix="aurora-test-") as temp:
            subprocess.run([sys.executable, "-m", "venv", temp], check=True)
            exe = Path(temp) / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
            subprocess.run([str(exe), "-m", "pip", "install", str(wheel)], check=True)
            script = (
                "import slamtec_aurora_sdk as sdk\n"
                f"assert sdk.__version__ == {get_version()!r}\n"
                "with sdk.AuroraSDK() as session:\n"
                "    print(session.get_version_info())\n"
                "    assert session.poi and session.persistence_map\n"
            )
            subprocess.run([str(exe), "-I", "-c", script], check=True, cwd=temp)
        return True
    except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"Package test failed: {exc}")
        return False


def main():
    """Main function."""
    parser = argparse.ArgumentParser(description="Build Aurora Python SDK packages")
    parser.add_argument("--all-platforms", action="store_true", 
                       help="Build packages for all supported platforms")
    parser.add_argument("--platforms", nargs="+", 
                       help="Build packages for specific platforms (e.g., linux_x86_64 linux_aarch64 win64)")
    parser.add_argument("--clean", action="store_true",
                       help="Clean build artifacts before building")
    parser.add_argument("--test", action="store_true",
                       help="Test the built package after building")
    
    args = parser.parse_args()
    
    print("="*60)
    print("SLAMTEC Aurora Python SDK Package Builder")
    print("="*60)
    
    version = get_version()
    platforms = get_supported_platforms()
    
    print(f"SDK Version: {version}")
    print(f"Available platforms: {', '.join(platforms)}")
    
    # Determine which platforms to build
    if args.all_platforms:
        target_platforms = platforms
        print("Building packages for all supported platforms")
    elif args.platforms:
        target_platforms = args.platforms
        # Validate platforms
        for platform in target_platforms:
            if platform not in platforms:
                print(f"Error: Platform '{platform}' not supported")
                print(f"Available platforms: {', '.join(platforms)}")
                sys.exit(1)
        print(f"Building packages for specified platforms: {', '.join(target_platforms)}")
    else:
        target_platforms = None  # Current platform only
        import platform
        system = platform.system().lower()
        machine = platform.machine().lower()
        print(f"Building package for current platform: {system} {machine}")
    
    print()
    
    # Build the packages
    success = build_package(target_platforms=target_platforms, clean=args.clean)
    
    if not success:
        print("❌ Package build failed")
        sys.exit(1)
    
    print("✅ Package build successful")
    
    # Test the package if requested
    if args.test:
        print("\nTesting built packages...")
        test_success = test_package()
        if not test_success:
            print("❌ Package test failed")
            sys.exit(1)
        print("✅ Package test successful")
    
    # Show built packages
    project_root = Path(__file__).parent.parent
    wheels_dir = project_root / "wheels"
    
    if wheels_dir.exists():
        wheel_files = list(wheels_dir.glob("*.whl"))
        if wheel_files:
            print(f"\nBuilt packages available in {wheels_dir}:")
            wheel_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
            for wheel in wheel_files:
                size_mb = wheel.stat().st_size / (1024 * 1024)
                print(f"  {wheel.name} ({size_mb:.1f} MB)")
            
            print(f"\nTo install a package:")
            print(f"  pip install wheels/<package_name>.whl")
            try:
                print(f"  pip install wheels/{host_wheel().name}")
            except (FileNotFoundError, RuntimeError):
                print("No wheel for this host was built.")
    else:
        # Fallback to dist directory
        dist_dir = project_root / "python_bindings" / "dist"
        if dist_dir.exists():
            wheel_files = list(dist_dir.glob("*.whl"))
            if wheel_files:
                print(f"\nBuilt packages in {dist_dir}:")
                wheel_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
                for wheel in wheel_files:
                    size_mb = wheel.stat().st_size / (1024 * 1024)
                    print(f"  {wheel.name} ({size_mb:.1f} MB)")
    
    print("\n" + "="*60)
    print("Build completed successfully!")
    print("="*60)


if __name__ == "__main__":
    main()
