import json
from dataclasses import asdict
from pathlib import Path

from tachyonpulse.models import ProfileEvent


def export_jsonl(
    events: list[ProfileEvent],
    destination: str,
) -> None:
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        for event in events:
            file.write(json.dumps(asdict(event)) + "\n")