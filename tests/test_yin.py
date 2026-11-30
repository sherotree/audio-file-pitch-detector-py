"""Tests for the YIN pitch estimator."""

import numpy as np

from audio_file_pitch_detector.yin import yin_pitch


def _tone(freq: float, sr: int = 22050, duration: float = 0.1) -> np.ndarray:
    t = np.arange(int(sr * duration)) / sr
    return (0.5 * np.sin(2 * np.pi * freq * t)).astype(np.float64)


def test_yin_detects_a4():
    sr = 22050
    frame = _tone(440.0, sr=sr, duration=2048 / sr)
    freq, confidence = yin_pitch(frame, sr)
    assert freq is not None
    assert abs(freq - 440.0) < 2.0
    assert confidence > 0.5


def test_yin_detects_c4():
    sr = 22050
    # C4 ≈ 261.63 Hz
    frame = _tone(261.625565, sr=sr, duration=2048 / sr)
    freq, _ = yin_pitch(frame, sr, fmin=80.0, fmax=500.0)
    assert freq is not None
    assert abs(freq - 261.63) < 2.0


def test_yin_silence_is_unvoiced():
    frame = np.zeros(2048, dtype=np.float64)
    freq, confidence = yin_pitch(frame, 22050)
    assert freq is None
    assert confidence == 0.0
