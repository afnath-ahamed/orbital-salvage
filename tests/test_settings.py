import pytest

from settings import Settings


@pytest.fixture
def settings():
    return Settings()


def test_initial_ship_speed(settings):
    assert settings.ship_speed == 1.5


def test_initial_pulse_speed(settings):
    assert settings.pulse_speed == 2.5


def test_pulse_limit(settings):
    assert settings.pulses_allowed == 4


def test_difficulty_increases_fleet_speed(settings):
    assert settings.alien_speed == 1.0

    settings.increase_difficulty()

    assert settings.alien_speed == pytest.approx(1.1)


def test_fleet_speed_stops_at_cap(settings):
    for _ in range(20):
        settings.increase_difficulty()
        assert settings.alien_speed <= 3.0

    assert settings.alien_speed == 3.0


def test_difficulty_keeps_ship_speed_pulse_speed_and_points_fixed(settings):
    settings.increase_difficulty()

    assert settings.ship_speed == 1.5
    assert settings.pulse_speed == 2.5
    assert settings.probe_points == 50


def test_reset_dynamic_settings_restores_base_fleet_speed(settings):
    settings.increase_difficulty()
    assert settings.alien_speed > 1.0

    settings.initialize_dynamic_settings()

    assert settings.alien_speed == 1.0
