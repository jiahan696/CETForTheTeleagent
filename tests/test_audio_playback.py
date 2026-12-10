"""Tests for the shared playback helpers (no GUI involved)."""
from __future__ import annotations

import os
import time
import unittest
import wave
from pathlib import Path

from cetapp import audio_playback as ap


def _tiny_wav(path: Path, seconds: float = 0.3, rate: int = 8000) -> Path:
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(rate)
        handle.writeframes(b"\x00\x10" * int(rate * seconds))
    return path


class ProbeTests(unittest.TestCase):
    def test_missing_file_returns_none(self) -> None:
        self.assertIsNone(ap.probe_audio("C:/definitely/not/here.mp3"))

    def test_probe_real_m4a_when_available(self) -> None:
        candidate = Path(os.environ.get("APPDATA", "")) / (
            "CETGlassLab/papers/paper-5231fe8d12/listening.m4a"
        )
        if not candidate.is_file():
            self.skipTest("sample m4a not present")
        info = ap.probe_audio(candidate)
        assert info is not None
        self.assertEqual(info.codec, "aac")
        self.assertGreater(info.duration_ms, 60_000)
        self.assertGreater(info.sample_rate, 8000)
        self.assertIn("AAC", info.describe())

    def test_probe_wav(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = _tiny_wav(Path(tmp) / "a.wav")
            info = ap.probe_audio(path)
            assert info is not None
            self.assertEqual(info.codec, "pcm_s16le")
            self.assertEqual(info.sample_rate, 8000)


class CacheTests(unittest.TestCase):
    def test_cache_path_is_stable_and_changes_with_file(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            path = _tiny_wav(Path(tmp) / "a.wav")
            first = ap.wav_cache_path(path)
            self.assertEqual(first, ap.wav_cache_path(path))
            time.sleep(0.01)
            path.write_bytes(path.read_bytes() + b"\x00\x00")
            self.assertNotEqual(first, ap.wav_cache_path(path))


class ConvertTests(unittest.TestCase):
    def test_convert_wav_roundtrip_and_cache(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            source = _tiny_wav(Path(tmp) / "source.wav", seconds=0.5)
            target = ap.convert_to_wav(source)
            self.assertTrue(target.is_file())
            self.assertGreater(target.stat().st_size, 44)
            mtime = target.stat().st_mtime
            again = ap.convert_to_wav(source)
            self.assertEqual(target, again)
            self.assertEqual(mtime, again.stat().st_mtime)


class MessageTests(unittest.TestCase):
    def test_format_errors_mention_conversion(self) -> None:
        info = ap.AudioInfo(Path("x.m4a"), "mov", "aac", 10_000, 44100, 2)
        message = ap.error_message(RuntimeError("PlatformException 格式错误 mediasink"), info, Path("x.m4a"))
        self.assertIn("WAV", message)
        self.assertIn("AAC", message)

    def test_timeout_message(self) -> None:
        message = ap.error_message(TimeoutError("timeout"), None, Path("x.mp3"))
        self.assertIn("超时", message)

    def test_missing_file_message(self) -> None:
        message = ap.error_message(None, None, Path("C:/nope/none.mp3"))
        self.assertIn("不存在", message)


class SessionTests(unittest.TestCase):
    def test_seek_state_initialised(self) -> None:
        session = ap.PlaybackSession(
            page=None,
            on_position=lambda e: None,
            on_state=lambda e: None,
            on_duration=lambda e: None,
        )
        self.assertFalse(session._fallback_active)
        self.assertIsNone(session._fallback_task)
        self.assertFalse(session.used_fallback)


if __name__ == "__main__":
    unittest.main()
