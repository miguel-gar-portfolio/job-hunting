from __future__ import annotations

from pathlib import Path
from typing import Any

from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, sync_playwright

from matcher import FieldInfo, choose_select_option, match_field


CONTROL_SELECTOR = "input, textarea, select"


def autofill_url(
    url: str,
    profile_values: dict[str, str],
    *,
    headless: bool = False,
    slow_mo: int = 50,
) -> None:
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless, slow_mo=slow_mo)
        page = browser.new_page()

        print(f"Opening {url}")
        page.goto(url, wait_until="domcontentloaded")
        _wait_for_page(page)

        summary = fill_page(page, profile_values)
        _print_summary(summary)

        input(
            "\nReview the page in the browser. "
            "Press Enter here when you are done; the script will then close the browser. "
            "It will not submit the application for you."
        )
        browser.close()


def fill_page(page: Page, profile_values: dict[str, str]) -> dict[str, list[str]]:
    controls = page.locator(CONTROL_SELECTOR)
    total = controls.count()
    summary: dict[str, list[str]] = {"filled": [], "skipped": [], "unmatched": []}

    for index in range(total):
        control = controls.nth(index)
        try:
            if not control.is_visible():
                continue
            field = _read_field(control, index)
        except PlaywrightTimeoutError:
            continue

        match = match_field(field, profile_values)
        if not match:
            summary["unmatched"].append(_field_name(field))
            continue

        result = _fill_control(control, field, match.value)
        summary[result].append(f"{_field_name(field)} <- {match.profile_key}")

    return summary


def _wait_for_page(page: Page) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=5000)
    except PlaywrightTimeoutError:
        # Many job sites keep long-polling requests open; DOM readiness is enough for a first pass.
        pass


def _read_field(control: Any, index: int) -> FieldInfo:
    data = control.evaluate(
        """element => {
            const id = element.id || "";
            const labels = [];

            if (id) {
                document.querySelectorAll(`label[for="${CSS.escape(id)}"]`).forEach(label => {
                    labels.push(label.innerText || label.textContent || "");
                });
            }

            const wrappingLabel = element.closest("label");
            if (wrappingLabel) {
                labels.push(wrappingLabel.innerText || wrappingLabel.textContent || "");
            }

            const fieldContainer = element.closest("fieldset, .form-group, .field, .input, div");
            if (fieldContainer) {
                const legend = fieldContainer.querySelector("legend");
                if (legend) labels.push(legend.innerText || legend.textContent || "");
            }

            const options = element.tagName.toLowerCase() === "select"
                ? Array.from(element.options).map(option => option.textContent || option.value || "")
                : [];

            return {
                tag: element.tagName.toLowerCase(),
                input_type: (element.getAttribute("type") || "").toLowerCase(),
                name: element.getAttribute("name") || "",
                field_id: id,
                label: labels.join(" "),
                placeholder: element.getAttribute("placeholder") || "",
                aria_label: element.getAttribute("aria-label") || "",
                value: element.value || "",
                options
            };
        }"""
    )

    return FieldInfo(
        index=index,
        tag=data["tag"],
        input_type=data["input_type"] or ("text" if data["tag"] == "input" else ""),
        name=data["name"],
        field_id=data["field_id"],
        label=data["label"],
        placeholder=data["placeholder"],
        aria_label=data["aria_label"],
        value=data["value"],
        options=tuple(data["options"]),
    )


def _fill_control(control: Any, field: FieldInfo, value: str) -> str:
    if field.value and field.input_type not in {"checkbox", "radio", "file"}:
        return "skipped"

    if field.input_type == "file":
        path = Path(value).expanduser()
        if path.exists():
            control.set_input_files(str(path))
            return "filled"
        return "skipped"

    if field.tag == "select":
        option = choose_select_option(field.options, value)
        if not option:
            return "skipped"
        control.select_option(label=option)
        return "filled"

    if field.input_type in {"checkbox", "radio"}:
        if value.strip().lower() in {"yes", "y", "true"}:
            control.check()
            return "filled"
        if value.strip().lower() in {"no", "n", "false"}:
            return "skipped"
        return "skipped"

    control.fill(value)
    return "filled"


def _field_name(field: FieldInfo) -> str:
    return field.label or field.placeholder or field.name or field.field_id or f"field #{field.index + 1}"


def _print_summary(summary: dict[str, list[str]]) -> None:
    print("\nAutofill summary")
    for key in ("filled", "skipped", "unmatched"):
        items = summary[key]
        print(f"- {key}: {len(items)}")
        for item in items[:12]:
            print(f"  - {item}")
        if len(items) > 12:
            print(f"  - ... {len(items) - 12} more")
