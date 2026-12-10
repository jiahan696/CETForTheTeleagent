"""Map listening items to the paper's written questions (number 1-25)."""
from __future__ import annotations

import re
from typing import Any

_RANGE = re.compile(r"questions?\s+(\d+)\s*(?:to|through|[-–—])\s*(\d+)", re.IGNORECASE)
_SINGLE = re.compile(r"question\s+(\d+)", re.IGNORECASE)


def question_numbers(lines: list[dict[str, Any]] | None) -> list[int]:
    """Question numbers announced in a transcript block ("Questions 1 to 4 ...")."""
    numbers: list[int] = []
    for line in lines or []:
        text = str(line.get("text") or "")
        for match in _RANGE.finditer(text):
            low, high = int(match.group(1)), int(match.group(2))
            if 0 < low <= high <= 100:
                numbers.extend(range(low, high + 1))
        for match in _SINGLE.finditer(text):
            number = int(match.group(1))
            if 0 < number <= 100 and number not in numbers:
                numbers.append(number)
    return numbers


def paper_questions(paper: dict[str, Any] | None) -> list[dict[str, Any]]:
    listening = (paper or {}).get("listening") or {}
    collected: list[dict[str, Any]] = []
    for section in listening.get("sections") or []:
        for question in section.get("questions") or []:
            if isinstance(question, dict):
                collected.append(question)
    if not collected:
        for question in (paper or {}).get("questions") or []:
            if isinstance(question, dict):
                collected.append(question)

    def order(question: dict[str, Any]) -> int:
        try:
            return int(question.get("number") or 0)
        except (TypeError, ValueError):
            return 0

    return sorted(collected, key=order)


def questions_for_item(
    paper: dict[str, Any] | None, item: dict[str, Any] | None
) -> list[dict[str, Any]]:
    """Questions that belong to the currently selected listening item."""
    if not paper or not item:
        return []
    wanted = set(question_numbers(item.get("lines")))
    if not wanted:
        return []
    return [q for q in paper_questions(paper) if _number(q) in wanted]


def _number(question: dict[str, Any]) -> int:
    try:
        return int(question.get("number") or 0)
    except (TypeError, ValueError):
        return 0


def format_option(index: int, text: str) -> str:
    label = chr(ord("A") + index) if index < 26 else str(index + 1)
    return f"{label}. {text}"
