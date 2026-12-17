"""Brief loading and validation (ticket C1.1).

A brief is plain JSON, independent of any provider format. Validation runs
before any rendering and names the offending scene IDs.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

REQUIRED_TOP = ("id", "mode", "series", "premise", "language", "target_seconds", "scenes")
REQUIRED_SCENE = ("id", "start", "end", "line", "visual")
MODES = ("fixture", "draft")
DURATION_TOLERANCE = 0.25  # seconds, from spec C1.3


class BriefError(ValueError):
    """Raised with every validation problem found, not just the first."""

    def __init__(self, errors: list[str]):
        self.errors = errors
        super().__init__("invalid brief:\n  - " + "\n  - ".join(errors))


@dataclass(frozen=True)
class Scene:
    id: str
    start: float
    end: float
    line: str
    visual: str

    @property
    def duration(self) -> float:
        return self.end - self.start


@dataclass(frozen=True)
class Brief:
    id: str
    mode: str
    series: str
    premise: str
    language: str
    target_seconds: float
    scenes: tuple[Scene, ...]

    @property
    def duration(self) -> float:
        return self.scenes[-1].end if self.scenes else 0.0


def _num(v: object) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate(data: dict) -> Brief:
    """Return a Brief or raise BriefError listing all problems."""
    errors: list[str] = []
    if not isinstance(data, dict):
        raise BriefError(["brief must be a JSON object"])

    for key in REQUIRED_TOP:
        if key not in data:
            errors.append(f"missing field '{key}'")
    if errors:
        raise BriefError(errors)

    if data["mode"] not in MODES:
        errors.append(f"mode must be one of {MODES}, got {data['mode']!r}")
    if not _num(data["target_seconds"]) or data["target_seconds"] <= 0:
        errors.append("target_seconds must be a positive number")
    raw_scenes = data["scenes"]
    if not isinstance(raw_scenes, list) or not raw_scenes:
        errors.append("scenes must be a non-empty list")
        raise BriefError(errors)

    scenes: list[Scene] = []
    seen: set[str] = set()
    for i, s in enumerate(raw_scenes):
        label = s.get("id", f"#{i}") if isinstance(s, dict) else f"#{i}"
        if not isinstance(s, dict):
            errors.append(f"scene {label}: must be an object")
            continue
        missing = [k for k in REQUIRED_SCENE if k not in s]
        if missing:
            errors.append(f"scene {label}: missing {', '.join(missing)}")
            continue
        if s["id"] in seen:
            errors.append(f"scene {label}: duplicate scene id")
        seen.add(s["id"])
        if not (_num(s["start"]) and _num(s["end"])):
            errors.append(f"scene {label}: start/end must be numbers")
            continue
        if s["start"] < 0:
            errors.append(f"scene {label}: start must be >= 0")
        if s["end"] <= s["start"]:
            errors.append(f"scene {label}: end ({s['end']}) must be after start ({s['start']})")
        if not str(s["line"]).strip():
            errors.append(f"scene {label}: line is empty")
        scenes.append(Scene(str(s["id"]), float(s["start"]), float(s["end"]), str(s["line"]), str(s["visual"])))

    # Order and overlap, in listed order.
    for a, b in zip(scenes, scenes[1:]):
        if b.start < a.end:
            if b.start < a.start:
                errors.append(f"scenes {a.id} and {b.id}: out of time order")
            else:
                errors.append(f"scenes {a.id} and {b.id}: overlap ({a.id} ends {a.end}, {b.id} starts {b.start})")
        elif b.start > a.end:
            errors.append(f"scenes {a.id} and {b.id}: gap of {b.start - a.end:g}s")
    if scenes and scenes[0].start != 0:
        errors.append(f"scene {scenes[0].id}: first scene must start at 0")

    if scenes and _num(data["target_seconds"]):
        final = scenes[-1].end
        if abs(final - data["target_seconds"]) > DURATION_TOLERANCE:
            errors.append(
                f"final duration {final:g}s differs from target_seconds {data['target_seconds']:g}s "
                f"by more than {DURATION_TOLERANCE}s"
            )

    if errors:
        raise BriefError(errors)
    return Brief(
        id=str(data["id"]),
        mode=data["mode"],
        series=str(data["series"]),
        premise=str(data["premise"]),
        language=str(data["language"]),
        target_seconds=float(data["target_seconds"]),
        scenes=tuple(scenes),
    )


def load(path: str | Path) -> Brief:
    p = Path(path)
    if not p.is_file():
        raise BriefError([f"brief file not found: {p}"])
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise BriefError([f"{p}: not valid JSON ({e.msg} at line {e.lineno})"]) from e
    return validate(data)
