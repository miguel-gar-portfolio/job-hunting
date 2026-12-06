from __future__ import annotations

import argparse
from pathlib import Path

from browser import autofill_url
from profile import DEFAULT_PROFILE_PATH, ProfileError, flatten_profile, load_profile


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Fill common job application form fields from a local profile."
    )
    parser.add_argument("url", help="Job application URL to open and autofill.")
    parser.add_argument(
        "--profile",
        type=Path,
        default=DEFAULT_PROFILE_PATH,
        help="Path to your local JSON profile. Defaults to autofill/profile.local.json.",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Run without a visible browser. Not recommended because manual review is required.",
    )
    args = parser.parse_args()

    try:
        profile = flatten_profile(load_profile(args.profile))
    except ProfileError as exc:
        print(exc)
        return 1

    autofill_url(args.url, profile, headless=args.headless)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
