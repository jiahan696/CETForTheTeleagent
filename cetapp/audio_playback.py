"""Robust local audio playback for the listening pages.

flet_audio is a thin wrapper over the Flutter audio plugin: it only accepts a
local asset path or a URL, the service must be mounted before ``play()``, and a
failed/timed-out play call can otherwise leave the UI stuck on "loading".

This module centralises the workflow:

* probe the file with PyAV (real container/codec, not the extension),
* hand flet_audio an absolute path (works for non-ASCII paths on Windows),
* mount the service and wait until the player reports a duration,
* always guard ``play()`` with a timeout so the caller never hangs,
* if the player still refuses the file, transcode once to a cached PCM WAV with
  PyAV and retry — WAV is the format every desktop player accepts,
* translate failures into one actionable Chinese message instead of surfacing
  raw plugin errors such as "格式错误".
"""
from __future__ import annotations

import asyncio
import hashlib
import os

def _dbg(*args: object) -> None:
    if os.environ.get("CET_AUDIO_DEBUG"):
        print("[audio]", *args, flush=True)

import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

from .audio_fallback import fallback_player, slice_wav

PLAY_TIMEOUT_SEC = 12.0
START_CONFIRM_SEC = 4.0
MOUNT_TIMEOUT_SEC = 6.0
WAV_CACHE_DIRNAME = "audio_cache"

_FRIENDLY_BY_CODEC = {
    "aac": "AAC（常见于 M4A）",
    "mp3": "MP3",
    "opus": "Opus",
    "vorbis": "Vorbis（OGG）",
    "flac": "FLAC",
    "pcm_s16le": "WAV/PCM",
    "pcm_s24le": "WAV/PCM",
}


@dataclass(frozen=True)
class AudioInfo:
    """What the file really is, regardless of its extension."""

    path: Path
    container: str
    codec: str
    duration_ms: int
    sample_rate: int
    channels: int

    @property
    def extension(self) -> str:
        return self.path.suffix.lower()

    def describe(self) -> str:
        codec = _FRIENDLY_BY_CODEC.get(self.codec, self.codec or "未知编码")
        minutes, seconds = divmod(max(0, self.duration_ms) // 1000, 60)
        layout = "立体声" if self.channels >= 2 else "单声道"
        return f"{codec} · {self.sample_rate} Hz · {layout} · {minutes}:{seconds:02d}"


class AudioPlaybackError(RuntimeError):
    """A playable source could not be prepared or the player refused it."""


def probe_audio(path: Path | str) -> AudioInfo | None:
    """Read container/codec/duration with PyAV; None when the file is unreadable."""
    source = Path(path)
    if not source.is_file():
        return None
    try:
        import av

        with av.open(str(source)) as container:
            if not container.streams.audio:
                return None
            stream = container.streams.audio[0]
            duration = 0
            if container.duration:
                duration = int(container.duration / 1000)
            elif stream.duration and stream.time_base:
                duration = int(float(stream.duration * stream.time_base) * 1000)
            return AudioInfo(
                path=source,
                container=(container.format.name or "").split(",")[0],
                codec=stream.codec_context.name or "",
                duration_ms=duration,
                sample_rate=int(getattr(stream, "rate", 0) or 0),
                channels=int(getattr(stream, "channels", 0) or 0),
            )
    except Exception:
        return None


def cache_dir() -> Path:
    from .store import default_data_dir

    target = Path(default_data_dir()) / WAV_CACHE_DIRNAME
    target.mkdir(parents=True, exist_ok=True)
    return target


def wav_cache_path(source: Path) -> Path:
    try:
        stat = source.stat()
        key = f"{source.resolve()}|{stat.st_size}|{int(stat.st_mtime)}"
    except OSError:
        key = str(source)
    digest = hashlib.sha1(key.encode("utf-8", "replace")).hexdigest()[:16]
    return cache_dir() / f"{digest}.wav"


def convert_to_wav(source: Path, *, on_progress: Callable[[float], None] | None = None) -> Path:
    """Decode any PyAV-readable file into a PCM WAV the player can always open."""
    target = wav_cache_path(source)
    if target.is_file() and target.stat().st_size > 44:
        return target
    import av
    import numpy as np
    import wave

    temporary = target.with_suffix(".part")
    with av.open(str(source)) as container:
        if not container.streams.audio:
            raise AudioPlaybackError("这个文件里没有音频轨道。")
        stream = container.streams.audio[0]
        rate = int(getattr(stream, "rate", 0) or 44100)
        channels = 2 if int(getattr(stream, "channels", 1) or 1) >= 2 else 1
        layout = "stereo" if channels == 2 else "mono"
        resampler = av.AudioResampler(format="s16", layout=layout, rate=rate)
        total_samples = 0
        expected = max(1, rate * max(1, int(container.duration or 0) // 1_000_000))
        with wave.open(str(temporary), "wb") as handle:
            handle.setnchannels(channels)
            handle.setsampwidth(2)
            handle.setframerate(rate)
            for frame in container.decode(stream):
                results = resampler.resample(frame)
                for out in results:
                    data = out.to_ndarray()
                    if channels == 1:
                        data = data.reshape(-1)
                    else:
                        data = data.reshape(-1, 2)
                    handle.writeframes(data.astype("<i2").tobytes())
                    total_samples += int(data.shape[0])
                    if on_progress and expected:
                        on_progress(min(0.99, total_samples / expected))
            for out in resampler.resample(None):
                data = out.to_ndarray()
                data = data.reshape(-1) if channels == 1 else data.reshape(-1, 2)
                handle.writeframes(data.astype("<i2").tobytes())
    os.replace(temporary, target)
    if on_progress:
        on_progress(1.0)
    return target


def error_message(exc: BaseException | None, info: AudioInfo | None, path: Path) -> str:
    """One actionable sentence for whatever the player complained about."""
    text = str(exc or "").lower()
    details = info.describe() if info else "无法识别音频编码"
    if "格式" in text or "format" in text or "mediasink" in text or "mediaengine" in text:
        return (
            f"播放器无法解码这段音频（{details}）。"
            "已在尝试自动转成 WAV 播放；如果仍然失败，请把音频转成 MP3/WAV 后重新导入。"
        )
    if "timeout" in text or isinstance(exc, asyncio.TimeoutError):
        return (
            f"播放器加载超时（{details}）。已自动转成 WAV 重试；仍失败请换 MP3/WAV 音频。"
        )
    if not path.is_file():
        return f"音频文件不存在：{path}"
    if exc is None:
        return f"播放失败（{details}）。"
    return f"播放失败：{exc}"


class PlaybackSession:
    """Owns one flet Audio service and hides its mounting/timeout quirks."""

    def __init__(
        self,
        page: Any,
        *,
        on_position: Callable[[Any], None],
        on_state: Callable[[Any], None],
        on_duration: Callable[[Any], None],
    ) -> None:
        self.page = page
        self.audio: Any = None
        self.source: str | None = None
        self.used_conversion = False
        self.used_fallback = False
        self._fallback_active = False
        self._fallback_task = None
        self._last_fallback_path: Path | None = None
        self._last_fallback_rate: float = 1.0
        self._last_fallback_end: float | None = None
        self.info: AudioInfo | None = None
        self._loaded = asyncio.Event()
        self._started = asyncio.Event()
        self._callbacks = (on_position, on_state, on_duration)

    # ------------------------------------------------------------------ setup
    def _release_current(self) -> None:
        audio = self.audio
        self.audio = None
        self.source = None
        self._loaded = asyncio.Event()
        if audio is None:
            return
        try:
            self.page.services.remove(audio)
        except (ValueError, AttributeError):
            pass

    def _create(self, source: str) -> Any:
        from flet_audio import Audio

        on_position, on_state, on_duration = self._callbacks

        def duration_hook(event: Any) -> None:
            self._loaded.set()
            on_duration(event)

        def loaded_hook(_event: Any = None) -> None:
            self._loaded.set()

        def position_hook(event: Any) -> None:
            position = getattr(event, "position", 0) or 0
            if position and position > 0:
                self._started.set()
            on_position(event)

        def state_hook(event: Any) -> None:
            if "PLAYING" in str(getattr(event, "state", "")):
                self._started.set()
            on_state(event)

        audio = Audio(
            src=source,
            autoplay=False,
            volume=0.9,
            on_position_change=position_hook,
            on_state_change=state_hook,
            on_duration_change=duration_hook,
            on_loaded=loaded_hook,
        )
        self.page.services.append(audio)
        try:
            self.page.update()
        except Exception:
            pass
        self.audio = audio
        self.source = source
        return audio

    async def prepare(self, path: Path) -> str:
        """Create the service for ``path`` (converting only if the player refuses)."""
        path = Path(path)
        if not path.is_file():
            raise AudioPlaybackError(f"音频文件不存在：{path}")
        self.info = probe_audio(path)
        if self.audio is not None and self.source == str(path):
            return str(path)
        self._release_current()
        self.used_conversion = False
        self._create(str(path))
        return str(path)

    async def ensure_ready(self, path: Path) -> None:
        """Wait until the player reports a duration (i.e. the source was accepted)."""
        if self.audio is None:
            await self.prepare(path)
        deadline = asyncio.get_event_loop().time() + MOUNT_TIMEOUT_SEC
        while asyncio.get_event_loop().time() < deadline:
            if self._loaded.is_set():
                return
            try:
                duration = await self.audio.get_duration()
                if getattr(duration, "in_milliseconds", 0):
                    self._loaded.set()
                    return
            except Exception:
                pass
            await asyncio.sleep(0.2)
        raise AudioPlaybackError("播放器没有加载出音频信息")

    async def convert_and_retry(self, path: Path) -> str:
        """Transcode to WAV, swap the service and return the new source."""
        wav = await asyncio.to_thread(convert_to_wav, Path(path))
        self._release_current()
        self.used_conversion = True
        self._create(str(wav))
        await asyncio.sleep(0.3)
        return str(wav)

    # ------------------------------------------------------------------ play
    async def play(
        self, path: Path, start_sec: float, *, rate: float = 1.0, end_sec: float | None = None
    ) -> None:
        """Start playback and confirm it really began.

        ``Audio.play()`` sometimes never returns even though audio is running, so
        the call is fired as a task and success is judged by the player's own
        state/position events. Only a lack of any event triggers conversion.
        """
        path = Path(path)
        if os.environ.get("CET_AUDIO_FORCE_FALLBACK"):
            self.info = probe_audio(path)
            await self._play_with_winsound(path, start_sec, rate=rate, end_sec=end_sec)
            return
        errors: list[BaseException] = []
        for attempt in range(2):
            try:
                if attempt == 0:
                    await self.prepare(path)
                    _dbg("prepared", self.source)
                await self.ensure_ready(path)
                _dbg("ready", self.source)
                if self.audio is None:
                    raise AudioPlaybackError("播放器未初始化")
                if rate and abs(float(self.audio.playback_rate or 1.0) - float(rate)) > 0.001:
                    self.audio.playback_rate = float(rate)
                    try:
                        self.audio.update()
                    except Exception:
                        pass
                self._started.clear()
                position = _duration_from_seconds(start_sec)
                task = asyncio.create_task(self.audio.play(position=position))
                task.add_done_callback(_swallow_task_result)
                try:
                    await asyncio.wait_for(self._started.wait(), timeout=START_CONFIRM_SEC)
                    _dbg("started ok")
                    return
                except asyncio.TimeoutError as exc:
                    errors.append(exc)
                    _dbg("no start within", START_CONFIRM_SEC, "s")
                    try:
                        task.cancel()
                    except Exception:
                        pass
            except asyncio.TimeoutError as exc:
                errors.append(exc)
            except Exception as exc:  # plugin errors arrive as generic exceptions
                errors.append(exc)
            if attempt == 0:
                try:
                    _dbg("converting to wav")
                    await self.convert_and_retry(path)
                    _dbg("converted ->", self.source)
                except Exception as exc:
                    errors.append(exc)
                    break
        try:
            await self._play_with_winsound(path, start_sec, rate=rate, end_sec=end_sec)
            return
        except Exception as exc:
            errors.append(exc)
        raise AudioPlaybackError(error_message(errors[-1] if errors else None, self.info, path))

    async def play_fallback(
        self, path: Path, start_sec: float = 0.0, *, end_sec: float | None = None, rate: float = 1.0
    ) -> None:
        """Play through winmm even when the flet player is unusable (VM / no MF)."""
        self.info = probe_audio(path)
        await self._play_with_winsound(path, start_sec, rate=rate, end_sec=end_sec)

    async def _play_with_winsound(
        self, path: Path, start_sec: float, *, rate: float, end_sec: float | None
    ) -> None:
        """Last resort: decode a WAV slice and play it through winmm.

        Progress is polled on the page's event loop — updating controls from the
        audio thread deadlocks a frozen Flet app.
        """
        if self.audio is not None:
            try:
                await asyncio.wait_for(self.audio.stop(), timeout=3)
            except Exception:
                pass
            self._release_current()
        wav, duration = await asyncio.to_thread(
            slice_wav, path, start_sec, end_sec, speed=rate
        )
        total = float(self.info.duration_ms) / 1000.0 if self.info else (end_sec or start_sec + duration)
        player = fallback_player(
            on_position=self._callbacks[0],
            on_state=self._callbacks[1],
        )
        self._cancel_fallback_watch()
        # make the UI aware of the real duration before progress starts
        try:
            import flet as ft

            self._callbacks[2](
                type("AudioEvent", (), {"duration": ft.Duration(milliseconds=int(total * 1000))})()
            )
        except Exception:
            pass
        self._last_fallback_path = Path(path)
        self._last_fallback_rate = rate
        self._last_fallback_end = end_sec
        player.play(wav, duration, offset=start_sec)
        self.used_fallback = True
        self._fallback_active = True
        self._fallback_task = asyncio.create_task(self._watch_fallback(player, start_sec))

    def _cancel_fallback_watch(self) -> None:
        task = getattr(self, "_fallback_task", None)
        self._fallback_task = None
        if task is not None and not task.done():
            try:
                task.cancel()
            except Exception:
                pass

    async def _watch_fallback(self, player: Any, start_sec: float) -> None:
        """Emit position/state events from the event loop while winmm plays."""
        on_position, on_state, _on_duration = self._callbacks
        try:
            from flet_audio import AudioState

            playing = type("AudioEvent", (), {"state": AudioState.PLAYING})()
            on_state(playing)
            while True:
                await asyncio.sleep(0.1)
                on_position(type("AudioEvent", (), {"position": player.position_ms})())
                if player.finished:
                    break
            on_state(type("AudioEvent", (), {"state": AudioState.COMPLETED})())
        except asyncio.CancelledError:
            raise
        except Exception:
            pass
        finally:
            self._fallback_active = False

    async def seek(self, position_sec: float) -> None:
        """Jump inside the current item (works for both playback engines)."""
        if self._fallback_active:
            path = self._last_fallback_path
            if path is None:
                return
            await self._play_with_winsound(
                path, position_sec, rate=self._last_fallback_rate, end_sec=self._last_fallback_end
            )
            return
        if self.audio is None:
            return
        try:
            await asyncio.wait_for(
                self.audio.seek(position=_duration_from_seconds(position_sec)), timeout=5
            )
        except Exception:
            pass

    async def pause(self) -> None:
        if self.audio is None:
            return
        try:
            await asyncio.wait_for(self.audio.pause(), timeout=5)
        except Exception:
            pass

    async def stop(self) -> None:
        self._stop_fallback()
        audio = self.audio
        if audio is None:
            return
        for action in ("stop", "pause"):
            try:
                await asyncio.wait_for(getattr(audio, action)(), timeout=4)
            except Exception:
                pass
        # dropping the service guarantees the engine cannot keep playing
        self._release_current()

    def release(self) -> None:
        self._stop_fallback()
        self._release_current()

    def _stop_fallback(self) -> None:
        self._cancel_fallback_watch()
        player = fallback_player(on_position=lambda e: None, on_state=lambda e: None)
        try:
            player.stop()
        except Exception:
            pass
        self.used_fallback = False

    def diagnostics(self, path: Path) -> str:
        info = self.info or probe_audio(path)
        if info is None:
            return f"文件：{path}\n大小：{path.stat().st_size / 1048576:.1f} MB\n无法解析音频头"
        return (
            f"文件：{path.name}\n"
            f"容器/编码：{info.container} / {info.codec}\n"
            f"采样率/声道：{info.sample_rate} Hz / {info.channels}\n"
            f"时长：{info.duration_ms / 1000:.0f} 秒\n"
            f"路径：{path}"
        )


def _duration_from_seconds(seconds: float) -> Any:
    """Integer milliseconds in a flet Duration — floats upset the client."""
    from flet_audio import Audio  # noqa: F401  (ensures flet is importable)
    import flet as ft

    return ft.Duration(milliseconds=int(round(max(0.0, float(seconds)) * 1000)))


def cleanup_cache(max_bytes: int = 512 * 1024 * 1024) -> None:
    """Keep the WAV cache from growing without bound."""
    folder = cache_dir()
    files = sorted(folder.glob("*.wav"), key=lambda p: p.stat().st_mtime)
    total = sum(p.stat().st_size for p in files)
    while files and total > max_bytes:
        victim = files.pop(0)
        try:
            total -= victim.stat().st_size
            victim.unlink()
        except OSError:
            break


def clear_cache() -> None:
    shutil.rmtree(cache_dir(), ignore_errors=True)


def _swallow_task_result(task: asyncio.Task) -> None:
    """A dangling play() task must not raise into the event loop."""
    try:
        task.exception()
    except (asyncio.CancelledError, Exception):
        pass
