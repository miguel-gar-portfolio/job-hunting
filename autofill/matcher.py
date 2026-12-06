from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class FieldInfo:
    index: int
    tag: str
    input_type: str
    name: str
    field_id: str
    label: str
    placeholder: str
    aria_label: str
    value: str
    options: tuple[str, ...] = ()


@dataclass(frozen=True)
class FieldMatch:
    profile_key: str
    value: str
    confidence: int
    reason: str


@dataclass(frozen=True)
class Rule:
    profile_key: str
    patterns: tuple[str, ...]
    min_confidence: int = 2


RULES: tuple[Rule, ...] = (
    Rule("personal.email", ("email", "e-mail")),
    Rule("personal.phone", ("phone", "mobile", "telephone", "cell")),
    Rule("personal.full_name", ("full name", "your name", "name"), 3),
    Rule("personal.first_name", ("first name", "given name", "forename")),
    Rule("personal.last_name", ("last name", "surname", "family name")),
    Rule("location.address", ("address", "street address")),
    Rule("location.city", ("city", "town")),
    Rule("location.state", ("state", "province", "region")),
    Rule("location.postal_code", ("postal", "zip", "post code", "postcode")),
    Rule("location.country", ("country",)),
    Rule("links.linkedin", ("linkedin", "linked in")),
    Rule("links.github", ("github", "git hub")),
    Rule("links.portfolio", ("portfolio", "website", "personal site")),
    Rule("job_preferences.work_authorization", ("authorized", "authorised", "work authorization", "eligible to work")),
    Rule("job_preferences.requires_sponsorship", ("sponsorship", "visa sponsorship", "require sponsorship")),
    Rule("job_preferences.notice_period", ("notice period", "start date", "availability")),
    Rule("job_preferences.salary_expectation", ("salary", "compensation", "expected pay")),
    Rule("job_preferences.remote_preference", ("remote", "hybrid", "work preference")),
    Rule("answers.why_interested", ("why are you interested", "why interested", "motivation")),
    Rule("answers.additional_information", ("additional information", "anything else", "comments")),
    Rule("documents.resume_path", ("resume", "cv", "curriculum vitae")),
    Rule("documents.cover_letter_path", ("cover letter", "motivation letter")),
)


SKIP_PATTERNS = (
    "password",
    "captcha",
    "security code",
    "credit card",
    "card number",
    "cvv",
    "ssn",
    "social security",
)


def match_field(field: FieldInfo, profile: dict[str, str]) -> FieldMatch | None:
    if _should_skip(field):
        return None

    haystack = _field_text(field)
    candidates = []
    for rule in RULES:
        if rule.profile_key not in profile:
            continue
        confidence = _score_rule(rule, field, haystack)
        if confidence >= rule.min_confidence:
            candidates.append(
                FieldMatch(
                    profile_key=rule.profile_key,
                    value=profile[rule.profile_key],
                    confidence=confidence,
                    reason=f"matched {rule.profile_key}",
                )
            )

    if not candidates:
        return None

    return max(candidates, key=lambda candidate: candidate.confidence)


def choose_select_option(options: Iterable[str], desired_value: str) -> str | None:
    cleaned_desired = _normalize(desired_value)
    if not cleaned_desired:
        return None

    normalized_options = [(_normalize(option), option) for option in options]
    for normalized, original in normalized_options:
        if normalized == cleaned_desired:
            return original

    for normalized, original in normalized_options:
        if cleaned_desired in normalized or normalized in cleaned_desired:
            return original

    yes_no = _yes_no(desired_value)
    if yes_no:
        for normalized, original in normalized_options:
            if normalized in {yes_no, f"{yes_no}."}:
                return original

    return None


def _should_skip(field: FieldInfo) -> bool:
    if field.input_type in {"hidden", "password", "submit", "button", "reset"}:
        return True

    text = _field_text(field)
    return any(pattern in text for pattern in SKIP_PATTERNS)


def _score_rule(rule: Rule, field: FieldInfo, haystack: str) -> int:
    score = 0
    for pattern in rule.patterns:
        pattern = _normalize(pattern)
        if _contains_phrase(haystack, pattern):
            score += 2
        if field.input_type and _contains_phrase(_normalize(field.input_type), pattern):
            score += 1

    if field.input_type == "email" and rule.profile_key == "personal.email":
        score += 4
    if field.input_type == "tel" and rule.profile_key == "personal.phone":
        score += 4
    if field.input_type == "url" and rule.profile_key.startswith("links."):
        score += 1

    return score


def _field_text(field: FieldInfo) -> str:
    return _normalize(
        " ".join(
            item
            for item in (
                field.name,
                field.field_id,
                field.label,
                field.placeholder,
                field.aria_label,
            )
            if item
        )
    )


def _contains_phrase(haystack: str, needle: str) -> bool:
    return bool(re.search(rf"(^|[^a-z0-9]){re.escape(needle)}([^a-z0-9]|$)", haystack))


def _normalize(value: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[_\-]+", " ", value.lower())).strip()


def _yes_no(value: str) -> str | None:
    normalized = _normalize(value)
    if normalized in {"yes", "y", "true"}:
        return "yes"
    if normalized in {"no", "n", "false"}:
        return "no"
    return None
