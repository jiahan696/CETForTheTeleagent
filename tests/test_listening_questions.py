"""Tests for mapping listening items to written questions."""
from __future__ import annotations

import unittest

from cetapp.listening_questions import format_option, question_numbers, questions_for_item


def _lines(*texts: str) -> list[dict[str, str]]:
    return [{"text": text} for text in texts]


class QuestionNumberTests(unittest.TestCase):
    def test_range_announcement(self) -> None:
        numbers = question_numbers(_lines("Questions 1 to 4 are based on the conversation you have just heard."))
        self.assertEqual(numbers, [1, 2, 3, 4])

    def test_single_question(self) -> None:
        numbers = question_numbers(_lines("Question 9. What does the woman suggest?"))
        self.assertEqual(numbers, [9])

    def test_no_announcement(self) -> None:
        self.assertEqual(question_numbers(_lines("Conversation 1", "Hello there.")), [])

    def test_dash_and_through(self) -> None:
        self.assertEqual(question_numbers(_lines("Questions 5-8")), [5, 6, 7, 8])
        self.assertEqual(question_numbers(_lines("questions 9 through 11")), [9, 10, 11])


class MappingTests(unittest.TestCase):
    def setUp(self) -> None:
        self.paper = {
            "listening": {
                "sections": [
                    {
                        "questions": [
                            {"number": i, "question": f"Q{i}", "options": ["a", "b", "c", "d"]}
                            for i in range(1, 9)
                        ]
                    }
                ]
            }
        }

    def test_maps_by_announced_range(self) -> None:
        item = {"label": "Conversation 1", "lines": _lines("Questions 1 to 4 are based on the conversation.")}
        matched = questions_for_item(self.paper, item)
        self.assertEqual([q["number"] for q in matched], [1, 2, 3, 4])

    def test_unknown_item_gets_nothing(self) -> None:
        item = {"label": "X", "lines": _lines("no numbers here")}
        self.assertEqual(questions_for_item(self.paper, item), [])

    def test_option_labels(self) -> None:
        self.assertEqual(format_option(0, "alpha"), "A. alpha")
        self.assertEqual(format_option(3, "delta"), "D. delta")


if __name__ == "__main__":
    unittest.main()
