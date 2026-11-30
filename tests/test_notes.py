"""Tests for equal-temperament note mapping."""

from audio_file_pitch_detector.notes import (
    frequency_to_note,
    midi_to_frequency,
    midi_to_note_name,
    parse_note_name,
)


def test_a4_is_440():
    note, freq, cents = frequency_to_note(440.0)
    assert note == "A4"
    assert freq == 440.0
    assert abs(cents) < 1e-6


def test_sharp_and_flat_cents():
    # Slightly sharp of A4.
    note, _, cents = frequency_to_note(442.0)
    assert note == "A4"
    assert cents > 0
    # Slightly flat.
    note, _, cents = frequency_to_note(438.0)
    assert note == "A4"
    assert cents < 0


def test_c4_roundtrip():
    midi = parse_note_name("C4")
    assert midi == 60
    assert midi_to_note_name(midi) == "C4"
    freq = midi_to_frequency(midi)
    note, _, cents = frequency_to_note(freq)
    assert note == "C4"
    assert abs(cents) < 1e-6


def test_parse_sharp():
    assert parse_note_name("C#4") == 61
    assert midi_to_note_name(61) == "C#4"
