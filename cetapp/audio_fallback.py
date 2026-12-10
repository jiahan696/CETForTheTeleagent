"""Fallback playback that does not use Media Foundation.

Some Windows environments (notably VMs, Windows N editions, machines with no
usable MF audio sink) fail with ``MediaEngine error ... 创建 mediasink 失败``.
This module decodes a range with PyAV into a PCM WAV and plays it through winmm
(``winsound``), which works anywhere an audio endpoint exists.
"""
from __future__ import annotations

import hashlib
import os

import threading
import time
import wave
from pathlib import Path
from typing import Any, Callable

from .store import default_data_dir

_CACHE_DIRNAME = "audio_cache"


def _cache_dir() -> Path:
    target = Path(default_data_dir()) / _CACHE_DIRNAME
    target.mkdir(parents=True, exist_ok=True)
    return target


def slice_wav(
    source: Path | str,
    start_sec: float = 0.0,
    end_sec: float | None = None,
    *,
    speed: float = 1.0,
    sample_rate: int = 44100,
) -> tuple[Path, float]:
    """Cut ``[start, end)`` out of any PyAV-readable file into a PCM WAV.

    Returns ``(wav_path, duration_seconds)``; the result is cached by file state.
    """
    import av

    source = Path(source)
    stat = source.stat()
    key = (
        f"{source.resolve()}|{stat.st_size}|{int(stat.st_mtime)}|"
        f"{start_sec:.3f}|{end_sec if end_sec is None else f'{end_sec:.3f}'}|{speed:.3f}"
    )
    digest = hashlib.sha1(key.encode("utf-8", "replace")).hexdigest()[:16]
    target = _cache_dir() / f"slice-{digest}.wav"
    if target.is_file() and target.stat().st_size > 44:
        with wave.open(str(target), "rb") as handle:
            return target, handle.getnframes() / float(handle.getframerate())

    rate = max(8000, int(sample_rate * max(0.25, min(4.0, speed))))
    temporary = target.with_suffix(".part")
    start_sample = max(0, int(round(start_sec * rate)))
    end_sample = None if end_sec is None else max(start_sample, int(round(end_sec * rate)))
    written = 0
    with av.open(str(source)) as container:
        if not container.streams.audio:
            raise RuntimeError("文件里没有音频轨道")
        stream = container.streams.audio[0]
        channels = 2 if int(getattr(stream, "channels", 1) or 1) >= 2 else 1
        layout = "stereo" if channels == 2 else "mono"
        resampler = av.AudioResampler(format="s16", layout=layout, rate=rate)
        cursor = 0
        with wave.open(str(temporary), "wb") as handle:
            handle.setnchannels(channels)
            handle.setsampwidth(2)
            handle.setframerate(rate)

            def take(data: Any) -> int:
                nonlocal cursor, written
                count = int(data.shape[0])
                lo = max(0, start_sample - cursor)
                hi = count if end_sample is None else min(count, end_sample - cursor)
                if hi > lo:
                    handle.writeframes(data[lo:hi].astype("<i2").tobytes())
                    written += hi - lo
                cursor += count
                return written

            for frame in container.decode(stream):
                for out in resampler.resample(frame):
                    data = out.to_ndarray()
                    data = data.reshape(-1) if channels == 1 else data.reshape(-1, 2)
                    take(data)
                if end_sample is not None and cursor >= end_sample:
                    break
            for out in resampler.resample(None):
                data = out.to_ndarray()
                data = data.reshape(-1) if channels == 1 else data.reshape(-1, 2)
                take(data)
    if written <= 0:
        try:
            temporary.unlink()
        except OSError:
            pass
        raise RuntimeError("这个区间里没有可播放的音频")
    os.replace(temporary, target)
    return target, written / float(rate)


class WinsoundPlayer:
    """Minimal WAV player with position events, driven by winmm via winsound."""

    def __init__(
        self,
        *,
        on_position: Callable[[Any], None],
        on_state: Callable[[Any], None],
    ) -> None:
        self._on_position = on_position
        self._on_state = on_state
        self._thread: threading.Thread | None = None
        self._stop = threading.Event()
        self._playing = False
        self._duration = 0.0
        self._offset = 0.0
        self._position_ms = 0
        self._finished = False

    @property
    def active(self) -> bool:
        return self._playing

    def _emit_state(self, name: str) -> None:
        try:
            from flet_audio import AudioState

            state = getattr(AudioState, name)
        except Exception:
            state = name  # type: ignore[assignment]
        event = type("AudioEvent", (), {"state": state})()
        try:
            self._on_state(event)
        except Exception:
            pass

    def stop(self) -> None:
        self._stop.set()
        self._playing = False
        try:
            import winsound

            winsound.PlaySound(None, winsound.SND_PURGE)
        except Exception:
            pass
        thread = self._thread
        if thread is not None and thread.is_alive():
            thread.join(timeout=1.0)
        self._thread = None

    def play(self, wav: Path, duration: float, *, offset: float = 0.0) -> None:
        """Play a WAV asynchronously; positions are reported as offset + elapsed."""
        import winsound

        self.stop()
        self._stop.clear()
        self._duration = max(0.05, float(duration))
        self._offset = float(offset)
        self._playing = True
        self._position_ms = int(self._offset * 1000)
        self._finished = False
        winsound.PlaySound(str(wav), winsound.SND_FILENAME | winsound.SND_ASYNC)
        started = time.monotonic()
        self._thread = threading.Thread(target=self._monitor, args=(started,), daemon=True)
        self._thread.start()

    def _monitor(self, started: float) -> None:
        """Record progress only: UI callbacks run on the page's event loop."""
        while not self._stop.is_set():
            elapsed = time.monotonic() - started
            self._position_ms = int((self._offset + min(elapsed, self._duration)) * 1000)
            if elapsed >= self._duration:
                break
            time.sleep(0.05)
        if self._stop.is_set():
            return
        self._finished = True
        self._playing = False

    @property
    def position_ms(self) -> int:
        return int(self._position_ms)

    @property
    def finished(self) -> bool:
        return bool(self._finished)


_FALLBACK: WinsoundPlayer | None = None


def fallback_player(
    *, on_position: Callable[[Any], None], on_state: Callable[[Any], None]
) -> WinsoundPlayer:
    global _FALLBACK
    if _FALLBACK is None:
        _FALLBACK = WinsoundPlayer(on_position=on_position, on_state=on_state)
    else:
        _FALLBACK._on_position = on_position
        _FALLBACK._on_state = on_state
    return _FALLBACK


def audio_output_hint() -> str:
    """Explain the most common cause when even the fallback cannot play."""
    return (
        "系统没有可用的音频输出设备，或 Windows 媒体组件不可用。"
        "请确认虚拟机已启用声卡（如 VMware 的「声卡」/ VirtualBox 的「音频」），"
        "或在设备管理中检查「声音、视频和游戏控制器」是否正常。"
    )
