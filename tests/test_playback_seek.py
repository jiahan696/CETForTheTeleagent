"""Unit-level check that seek reaches the player (no GUI needed)."""
import asyncio
import unittest

from cetapp.audio_playback import PlaybackSession


class FakeAudio:
    def __init__(self) -> None:
        self.calls: list[int] = []

    async def seek(self, position=None) -> None:
        self.calls.append(int(getattr(position, "in_milliseconds", 0)))

    async def stop(self) -> None:
        self.calls.append(-1)

    async def pause(self) -> None:
        self.calls.append(-2)


class SeekTests(unittest.TestCase):
    def _session(self) -> PlaybackSession:
        return PlaybackSession(
            page=None,
            on_position=lambda e: None,
            on_state=lambda e: None,
            on_duration=lambda e: None,
        )

    def test_seek_without_fallback_uses_player(self) -> None:
        session = self._session()
        audio = FakeAudio()
        session.audio = audio
        asyncio.run(session.seek(42.5))
        self.assertEqual(audio.calls, [42500])

    def test_seek_before_any_playback_is_noop(self) -> None:
        session = self._session()
        asyncio.run(session.seek(5.0))  # must not raise
        self.assertFalse(session._fallback_active)


if __name__ == "__main__":
    unittest.main()
