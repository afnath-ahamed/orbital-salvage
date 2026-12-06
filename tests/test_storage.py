import json
from pathlib import Path

import pytest

from storage import ScoreStorage


def test_missing_record_returns_zero(tmp_path):
    path = tmp_path / "high_score.json"

    assert ScoreStorage(path).load_high_score() == 0
    assert not path.exists()


def test_save_creates_record_and_new_storage_loads_it(tmp_path):
    path = tmp_path / "data" / "high_score.json"
    storage = ScoreStorage(path)

    storage.save_high_score(50)
    storage.save_high_score(150)

    assert json.loads(path.read_text(encoding="utf-8")) == {"high_score": 150}
    assert ScoreStorage(path).load_high_score() == 150


@pytest.mark.parametrize(
    "contents",
    [
        b"{",
        b"\xff",
        b"[]",
        b"{}",
        b'{"high_score": true}',
        b'{"high_score": "50"}',
        b'{"high_score": 50.0}',
        b'{"high_score": -1}',
    ],
)
def test_invalid_record_returns_zero(tmp_path, contents):
    path = tmp_path / "high_score.json"
    path.write_bytes(contents)

    assert ScoreStorage(path).load_high_score() == 0


def test_unreadable_record_returns_zero(tmp_path):
    path = tmp_path / "high_score.json"
    path.mkdir()

    assert ScoreStorage(path).load_high_score() == 0


def test_failed_replace_preserves_previous_record(tmp_path, monkeypatch):
    path = tmp_path / "high_score.json"
    storage = ScoreStorage(path)
    storage.save_high_score(50)

    def fail_replace(self, target):
        raise PermissionError("Cannot replace score file")

    monkeypatch.setattr(Path, "replace", fail_replace)

    with pytest.raises(PermissionError, match="Cannot replace score file"):
        storage.save_high_score(100)

    assert storage.load_high_score() == 50
    assert list(tmp_path.iterdir()) == [path]


def test_default_path_stays_the_same_across_working_directories(tmp_path, monkeypatch):
    home = tmp_path / "home"
    other_dir = tmp_path / "other"
    other_dir.mkdir()
    monkeypatch.setattr(Path, "home", lambda: home)

    ScoreStorage().save_high_score(150)
    monkeypatch.chdir(other_dir)

    storage = ScoreStorage()
    assert storage.path == home / ".orbital-salvage" / "high_score.json"
    assert storage.load_high_score() == 150


def test_invalid_score_cannot_overwrite_saved_record(tmp_path):
    storage = ScoreStorage(tmp_path / "high_score.json")
    storage.save_high_score(50)

    with pytest.raises(ValueError, match="nonnegative integer"):
        storage.save_high_score(True)

    assert storage.load_high_score() == 50
