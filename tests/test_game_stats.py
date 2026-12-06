import pytest

from game_stats import GameStats
from settings import Settings


@pytest.fixture
def stats():
    return GameStats(Settings())


def test_initial_stats(stats):
    assert (stats.score, stats.level, stats.ships_left) == (0, 1, 3)
    assert stats.high_score == 0


def test_reset_stats(stats):
    stats.score = 500
    stats.level = 4
    stats.ships_left = 1

    stats.reset_stats()

    assert (stats.score, stats.level, stats.ships_left) == (0, 1, 3)


def test_round_reset_preserves_high_score(stats):
    stats.high_score = 1000

    stats.reset_stats()

    assert stats.high_score == 1000


def test_high_score_updates_only_when_exceeded(stats):
    stats.high_score = 100

    for score in (50, 100):
        stats.score = score
        assert stats.update_high_score() is False
        assert stats.high_score == 100

    stats.score = 150
    assert stats.update_high_score() is True
    assert stats.high_score == 150
