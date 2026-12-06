import json
from contextlib import suppress
from pathlib import Path
from tempfile import NamedTemporaryFile


class ScoreStorage:
    """Save and retrieve the all-time high score."""

    def __init__(self, path=None):
        self.path = (
            Path(path)
            if path is not None
            else Path.home() / ".orbital-salvage" / "high_score.json"
        )

    def load_high_score(self):
        """Return zero when there is no valid saved record."""
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return 0

        if isinstance(data, dict):
            score = data.get("high_score")
            if type(score) is int and score >= 0:
                return score
        return 0

    def save_high_score(self, high_score):
        """Replace the record only after its new contents have been written."""
        if type(high_score) is not int or high_score < 0:
            raise ValueError("High score must be a nonnegative integer")

        contents = json.dumps({"high_score": high_score}, indent=4) + "\n"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temporary_path = None
        try:
            with NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=self.path.parent, delete=False
            ) as temporary_file:
                temporary_path = Path(temporary_file.name)
                temporary_file.write(contents)
            temporary_path.replace(self.path)
        finally:
            if temporary_path is not None:
                with suppress(OSError):
                    temporary_path.unlink(missing_ok=True)
