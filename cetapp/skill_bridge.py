"""skill_bridge.py — TeleAgent（sjzu-cet-express 技能）数据桥。

双向文件桥（零网络、零协议）：
  * exe → ``ai_bridge/pending/``：AI 未配置时交卷产生的写作/翻译评分任务；
  * 技能 → ``ai_bridge/done/``：TeleAgent 按 15 分制（rubric-cet.md）评完写回；
  * exe 启动/手动合并 → 历史成绩回填（merge_done_scores）。

配套使用：
  * 导入链数据互通：技能侧可将解析出的 cet-glass-paper/v1 试卷直接写入
    ``data/papers/<id>/paper.json``，exe 重载即可见（paperlib.reload 扫描目录）。
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .store import Store
from .utils import now_iso, uid

BRIDGE_SCHEMA = "cet-teleagent-bridge/v1"
BRIDGE_DIR_NAME = "ai_bridge"
PENDING = "pending"
DONE = "done"
ARCHIVE = "archive"


def bridge_dir(data_dir: Path | str) -> Path:
    return Path(data_dir) / BRIDGE_DIR_NAME


def _sub(data_dir: Path | str, name: str) -> Path:
    d = bridge_dir(data_dir) / name
    d.mkdir(parents=True, exist_ok=True)
    return d


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)


def write_score_task(
    data_dir: Path | str,
    *,
    level: str,
    paper_id: str,
    paper_title: str,
    writing_prompt: str,
    writing_answer: str,
    word_limit: tuple[int, int] | list[int],
    translation_prompt: str,
    translation_answer: str,
    translation_reference: str = "",
) -> dict[str, Any]:
    """AI 不可用时交卷：写 pending 任务（只写文件，不阻塞交卷）。"""
    task = {
        "schema": BRIDGE_SCHEMA,
        "kind": "score",
        "task_id": "score-" + uid()[:10],
        "status": "pending",
        "created_at": now_iso(),
        "level": level,
        "paper": {"id": paper_id, "title": paper_title},
        "writing": {
            "prompt": writing_prompt,
            "answer": writing_answer,
            "word_limit": list(word_limit),
            "scoring": "CET 写作 15 分制（rubric-cet.md）：分数+档次+依据+建议",
        },
        "translation": {
            "prompt": translation_prompt,
            "answer": translation_answer,
            "reference": translation_reference,
            "scoring": "CET 翻译 15 分制（rubric-cet.md）：分数+档次+依据+建议",
        },
    }
    _atomic_write_json(_sub(data_dir, PENDING) / f"{task['task_id']}.json", task)
    return task


def list_pending_tasks(data_dir: Path | str) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for path in sorted(_sub(data_dir, PENDING).glob("*.json")):
        try:
            task = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if task.get("schema") == BRIDGE_SCHEMA and task.get("kind") == "score":
            out.append(task)
    return out


def _normalize_subjective(raw: dict[str, Any] | None, kind: str) -> dict[str, Any]:
    data = raw if isinstance(raw, dict) else {}
    try:
        score15 = float(data.get("score_15", 0))
    except (TypeError, ValueError):
        score15 = 0.0
    score15 = max(0.0, min(15.0, score15))
    return {
        "kind": kind,
        "score_15": round(score15, 1),
        "score_106": round(score15 / 15.0 * 106.5, 1),
        "feedback": str(data.get("feedback", "")).strip(),
        "strengths": [str(x) for x in (data.get("strengths") or [])][:5],
        "improvements": [str(x) for x in (data.get("improvements") or [])][:5],
        "corrected_excerpt": str(data.get("corrected_excerpt", "")).strip(),
    }


def write_done(
    data_dir: Path | str,
    task_id: str,
    *,
    writing: dict[str, Any] | None,
    translation: dict[str, Any] | None,
) -> Path:
    """技能侧评完写 done 文件（exe 启动/手动合并时回填历史成绩）。"""
    pending = bridge_dir(data_dir) / PENDING / f"{task_id}.json"
    task: dict[str, Any] = {"task_id": task_id, "record_id": "", "level": "", "paper": {}}
    if pending.is_file():
        try:
            task = json.loads(pending.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    done = {
        "schema": BRIDGE_SCHEMA,
        "kind": "score",
        "task_id": task_id,
        "record_id": task.get("record_id", ""),
        "scored_by": "TeleAgent · sjzu-cet-express（15 分制 rubric-cet.md）",
        "scored_at": now_iso(),
        "writing": _normalize_subjective(writing, "writing"),
        "translation": _normalize_subjective(translation, "translation"),
    }
    path = _sub(data_dir, DONE) / f"{task_id}.json"
    _atomic_write_json(path, done)
    return path


def _recompute_record(record: dict[str, Any]) -> dict[str, Any]:
    sections = record.get("sections") or {}
    total = round(sum(float(v or 0) for v in sections.values()), 1)
    record["score"] = total
    return record


def merge_done_scores(store: Store, data_dir: Path | str) -> tuple[int, list[dict[str, Any]]]:
    """合并 done 评分到历史成绩；文件移入 archive。返回 (合并条数, 更新的记录列表)。"""
    done_dir = bridge_dir(data_dir) / DONE
    if not done_dir.is_dir():
        return 0, []
    merged = 0
    updated: list[dict[str, Any]] = []
    for path in sorted(done_dir.glob("*.json")):
        try:
            done = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if done.get("schema") != BRIDGE_SCHEMA or done.get("kind") != "score":
            continue
        task_id = str(done.get("task_id", ""))
        record_id = str(done.get("record_id", ""))
        record = None
        for row in store.data.get("history", []):
            if not isinstance(row, dict):
                continue
            if (task_id and row.get("bridge_task_id") == task_id) or (
                record_id and row.get("id") == record_id
            ):
                record = row
                break
        if record is None:
            # 没有匹配的历史记录：归档避免反复扫描，但不计入合并。
            _archive(path)
            continue
        writing = done.get("writing") or {}
        translation = done.get("translation") or {}
        changed = False
        for key, data in (("writing", writing), ("translation", translation)):
            if data.get("score_15") is None:
                continue
            record[key] = _normalize_subjective(data, key)
            sections = record.setdefault("sections", {})
            sections[key] = round(float(data.get("score_106", 0) or 0), 1)
            changed = True
        if changed:
            record["bridge_scored"] = True
            record["bridge_scored_at"] = done.get("scored_at", now_iso())
            record.pop("ai_scoring_error", None)
            record.pop("bridge_pending", None)
            _recompute_record(record)
            merged += 1
            updated.append(record)
        _archive(path)
    if merged:
        store.save()
    return merged, updated


def _archive(path: Path) -> None:
    archive = path.parent.parent / ARCHIVE
    archive.mkdir(parents=True, exist_ok=True)
    target = archive / path.name
    try:
        os.replace(str(path), str(target))
    except OSError:
        path.unlink(missing_ok=True)
