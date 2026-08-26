import argparse
import subprocess
from pathlib import Path


YOY_URL = "https://test.yoy.events/"
DEFAULT_PROFILE = "samsungs20ultra"
DEFAULT_PORT = "9222"
LEGACY_SAMSUNGS20ULTRA_PROFILE_DIR = Path("auth/chrome-cdp-profile")
PROFILE_ROOT = Path("auth/chrome-profiles")


def chrome_executable() -> Path:
    candidates = [
        Path("C:/Program Files/Google/Chrome/Application/chrome.exe"),
        Path("C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"),
    ]

    for candidate in candidates:
        if candidate.exists():
            return candidate

    raise FileNotFoundError("Chrome.exe not found in standard install paths.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", default=DEFAULT_PROFILE)
    parser.add_argument("--port", default=DEFAULT_PORT)
    args = parser.parse_args()

    profile_dir = profile_directory(args.profile)
    profile_dir.mkdir(parents=True, exist_ok=True)

    subprocess.Popen(
        [
            str(chrome_executable()),
            f"--remote-debugging-port={args.port}",
            f"--user-data-dir={profile_dir}",
            YOY_URL,
        ]
    )

    print(f"Opened Chrome auth profile '{args.profile}': {profile_dir}")
    print(f"Remote debugging port: {args.port}")


def profile_directory(profile_name: str) -> Path:
    if profile_name == DEFAULT_PROFILE and LEGACY_SAMSUNGS20ULTRA_PROFILE_DIR.exists():
        return LEGACY_SAMSUNGS20ULTRA_PROFILE_DIR.resolve()

    return (PROFILE_ROOT / profile_name).resolve()


if __name__ == "__main__":
    main()
