"""Result types for pitch analysis."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional, Sequence, Tuple


@dataclass(frozen=True)
class PitchFrame:
    """One analysis window in the pitch contour.

    Attributes:
        time: Window center time in seconds from the start of the analyzed audio.
        frequency: Estimated fundamental frequency in Hz, or ``None`` if unvoiced.
        note: Nearest 12-TET note name (for example ``"A4"``), or ``None`` if unvoiced.
        cents: Cents deviation from ``note`` (positive = sharp), or ``None`` if unvoiced.
    """

    time: float
    frequency: Optional[float]
    note: Optional[str]
    cents: Optional[float]

    @property
    def voiced(self) -> bool:
        """Whether this frame has a detected pitch."""
        return self.frequency is not None


@dataclass(frozen=True)
class PitchResult:
    """Pitch contour and summary statistics for an analyzed clip.

    Attributes:
        contour: Time series of per-frame pitch estimates.
        most_common_note: Modal note among voiced frames, or ``None`` if none voiced.
        average_frequency: Mean frequency (Hz) of voiced frames, or ``None``.
        frequency_range: ``(min_hz, max_hz)`` among voiced frames, or ``None``.
        unique_notes: Sorted unique note names among voiced frames.
        unique_note_count: Number of distinct notes detected.
        duration_analyzed: Length of audio that was analyzed, in seconds.
        sample_rate: Sample rate used for analysis.
        frame_count: Total number of analysis frames (voiced and unvoiced).
        voiced_frame_count: Number of frames with a detected pitch.
    """

    contour: Sequence[PitchFrame]
    most_common_note: Optional[str]
    average_frequency: Optional[float]
    frequency_range: Optional[Tuple[float, float]]
    unique_notes: Tuple[str, ...] = field(default_factory=tuple)
    unique_note_count: int = 0
    duration_analyzed: float = 0.0
    sample_rate: int = 0
    frame_count: int = 0
    voiced_frame_count: int = 0
