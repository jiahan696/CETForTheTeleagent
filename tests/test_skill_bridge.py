"""TeleAgent bridge tests: pending tasks, done scoring, history merge round-trip."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from cetapp.skill_bridge import (
    BRIDGE_SCHEMA,
    list_pending_tasks,
    merge_done_scores,
    write_done,
    write_score_task,
)
from cetapp.store import Store


def _record(store: Store, *, with_task: str | None = None) -> dict:
    record = {
        "id": "rec-1",
        "paper_id": "paper-1",
        "score": 0.0,
        "sections": {
            "listening": 100.0,
            "reading": 120.0,
            "writing": 0.0,
            "translation": 0.0,
        },
        "writing": {"kind": "writing", "score_15": 0, "score_106": 0, "feedback": ""},
        "translation": {"kind": "translation", "score_15": 0, "score_106": 0, "feedback": ""},
        "ai_scoring_error": "AI 未配置",
        "completed_at": "2026-12-06T10:00:00",
    }
    if with_task:
        record["bridge_task_id"] = with_task
        record["bridge_pending"] = True
    store.data["history"].append(record)
    store.save()
    return record


class BridgeTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.data_dir = Path(self.tmp.name)
        self.store = Store(self.data_dir / "user_data.json")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def _write_task(self) -> dict:
        return write_score_task(
            self.data_dir,
            level="CET-6",
            paper_id="paper-1",
            paper_title="Synthetic Paper",
            writing_prompt="Write an essay on technology.",
            writing_answer="Technology changes everything around us.",
            word_limit=(150, 200),
            translation_prompt="中国的科技创新取得了成就。",
            translation_answer="China has made progress in technology.",
            translation_reference="",
        )

    def test_write_and_list_pending(self) -> None:
        task = self._write_task()
        path = self.data_dir / "ai_bridge" / "pending" / (task["task_id"] + ".json")
        self.assertTrue(path.exists())
        pending = list_pending_tasks(self.data_dir)
        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0]["schema"], BRIDGE_SCHEMA)
        self.assertEqual(pending[0]["writing"]["answer"], "Technology changes everything around us.")
        self.assertEqual(pending[0]["writing"]["word_limit"], [150, 200])
        self.assertIn("15 分制", pending[0]["writing"]["scoring"])

    def test_merge_updates_history_and_recomputes_score(self) -> None:
        task = self._write_task()
        record = _record(self.store, with_task=task["task_id"])
        done_path = write_done(
            self.data_dir,
            task["task_id"],
            writing={"score_15": 12, "feedback": "结构清晰", "strengths": ["词汇多样"]},
            translation={"score_15": 9.5, "feedback": "信息完整"},
        )
        self.assertTrue(done_path.exists())
        merged, updated = merge_done_scores(self.store, self.data_dir)
        self.assertEqual(merged, 1)
        self.assertEqual(len(updated), 1)
        fresh = self.store.history()[0]
        expected_w = round(12.0 / 15.0 * 106.5, 1)
        expected_t = round(9.5 / 15.0 * 106.5, 1)
        self.assertEqual(fresh["writing"]["score_15"], 12.0)
        self.assertAlmostEqual(fresh["writing"]["score_106"], expected_w, places=1)
        self.assertEqual(fresh["translation"]["score_15"], 9.5)
        self.assertAlmostEqual(fresh["translation"]["score_106"], expected_t, places=1)
        self.assertAlmostEqual(fresh["score"], 100.0 + 120.0 + expected_w + expected_t, places=1)
        self.assertTrue(fresh["bridge_scored"])
        self.assertNotIn("ai_scoring_error", fresh)
        # done file moved to archive, pending remains for bookkeeping
        self.assertFalse(done_path.exists())
        archive = self.data_dir / "ai_bridge" / "archive" / (task["task_id"] + ".json")
        self.assertTrue(archive.exists())

    def test_unmatched_done_is_archived_without_merge(self) -> None:
        task = self._write_task()
        _record(self.store, with_task="other-task-id")
        write_done(
            self.data_dir,
            task["task_id"],
            writing={"score_15": 14},
            translation=None,
        )
        merged, updated = merge_done_scores(self.store, self.data_dir)
        self.assertEqual(merged, 0)
        self.assertEqual(updated, [])
        fresh = self.store.history()[0]
        self.assertAlmostEqual(fresh["score"], 0.0)

    def test_clamped_scores_and_partial_payloads(self) -> None:
        task = self._write_task()
        _record(self.store, with_task=task["task_id"])
        write_done(
            self.data_dir,
            task["task_id"],
            writing={"score_15": 99},
            translation={"score_15": -3},
        )
        merged, _ = merge_done_scores(self.store, self.data_dir)
        self.assertEqual(merged, 1)
        fresh = self.store.history()[0]
        self.assertEqual(fresh["writing"]["score_15"], 15.0)
        self.assertEqual(fresh["writing"]["score_106"], 106.5)
        self.assertEqual(fresh["translation"]["score_15"], 0.0)


if __name__ == "__main__":
    unittest.main()
