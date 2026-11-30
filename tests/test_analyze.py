"""Tests for the high-level analysis API."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from audio_file_pitch_detector import (
    PitchFrame,
    PitchResult,
    __version__,
    analyze,
    analyze_buffer,
    analyze_file,
)
from audio_file_pitch_detector.audio import write_sine_wav


def test_version():
    assert __version__ == "0.1.0"


def test_analyze_buffer_a4(a4_samples):
    samples, sr = a4_samples
    result = analyze_buffer(samples, sr, frame_size=2048, hop_size=512)
    assert isinstance(result, PitchResult)
    assert result.voiced_frame_count > 0
    assert result.most_common_note == "A4"
    assert result.average_frequency is not None
    assert abs(result.average_frequency - 440.0) < 3.0
    assert result.frequency_range is not None
    lo, hi = result.frequency_range
    assert lo <= 440.0 <= hi or abs(lo - 440) < 5
    assert result.unique_note_count >= 1
    assert "A4" in result.unique_notes
    assert all(isinstance(f, PitchFrame) for f in result.contour)


def test_analyze_file_wav(a4_wav: Path):
    result = analyze_file(a4_wav, max_duration=None)
    assert result.most_common_note == "A4"
    assert result.duration_analyzed == pytest.approx(1.0, abs=0.05)


def test_analyze_file_c4(c4_wav: Path):
    result = analyze_file(c4_wav, max_duration=None)
    assert result.most_common_note == "C4"


def test_analyze_silence(silence_wav: Path):
    result = analyze_file(silence_wav, max_duration=None)
    assert result.most_common_note is None
    assert result.average_frequency is None
    assert result.frequency_range is None
    assert result.unique_note_count == 0
    assert result.voiced_frame_count == 0


def test_analyze_numpy_via_analyze(a4_samples):
    samples, sr = a4_samples
    result = analyze(samples, sample_rate=sr)
    assert result.most_common_note == "A4"


def test_analyze_bytes_wav(a4_wav: Path):
    data = a4_wav.read_bytes()
    result = analyze(data, format_hint="wav", max_duration=None)
    assert result.most_common_note == "A4"


def test_max_duration_cap(fixtures_dir: Path):
    path = fixtures_dir / "long_a4.wav"
    write_sine_wav(path, 440.0, duration=3.0, sample_rate=22050)
    capped = analyze_file(path, max_duration=0.5)
    full = analyze_file(path, max_duration=None)
    assert capped.duration_analyzed == pytest.approx(0.5, abs=0.05)
    assert full.duration_analyzed == pytest.approx(3.0, abs=0.05)


def test_analyze_requires_sample_rate_for_array():
    with pytest.raises(ValueError, match="sample_rate"):
        analyze(np.zeros(1000, dtype=np.float32))


def test_mp3_when_ffmpeg_available(a4_mp3: Path):
    result = analyze_file(a4_mp3, max_duration=None)
    assert result.most_common_note == "A4"
    assert result.average_frequency is not None
    assert abs(result.average_frequency - 440.0) < 5.0


def test_m4a_when_ffmpeg_available(a4_m4a: Path):
    result = analyze_file(a4_m4a, max_duration=None)
    assert result.most_common_note == "A4"
    assert result.average_frequency is not None
    assert abs(result.average_frequency - 440.0) < 5.0


def test_frame_voiced_property(a4_samples):
    samples, sr = a4_samples
    result = analyze_buffer(samples, sr)
    voiced = [f for f in result.contour if f.voiced]
    assert voiced
    assert voiced[0].note is not None
    assert voiced[0].cents is not None
