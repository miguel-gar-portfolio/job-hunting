from __future__ import annotations

import json
from pathlib import Path
from typing import Any


DEFAULT_PROFILE_PATH = Path(__file__).with_name("profile.local.json")


class ProfileError(ValueError):
    """Raised when the local profile cannot be used."""


def load_profile(path: Path = DEFAULT_PROFILE_PATH) -> dict[str, Any]:
    if not path.exists():
        raise ProfileError(
            f"Profile file not found: {path}\n"
            "Copy autofill/profile.example.json to autofill/profile.local.json "
            "and replace the sample values with your own data."
        )

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ProfileError(f"Profile file is not valid JSON: {exc}") from exc

    if not isinstance(data, dict):
        raise ProfileError("Profile file must contain a JSON object.")

    return data


def flatten_profile(data: dict[str, Any]) -> dict[str, str]:
    values: dict[str, str] = {}

    def visit(prefix: str, value: Any) -> None:
        if isinstance(value, dict):
            for key, nested in value.items():
                next_prefix = f"{prefix}.{key}" if prefix else str(key)
                visit(next_prefix, nested)
            return

        if isinstance(value, list):
            values[prefix] = ", ".join(str(item) for item in value if item is not None)
            return

        if value is None:
            return

        values[prefix] = str(value)

    visit("", data)
    return values
