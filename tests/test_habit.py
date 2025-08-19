import pytest
from datetime import datetime, timedelta

# The __init__.py files should make this import work directly.
from src.habit import Habit


def test_no_completions():
    """Tests that a habit with no completions has a streak of 0."""
    h = Habit("Test", "daily")
    assert h.get_streak() == 0

def test_perfect_daily_streak():
    """Tests a perfect daily streak for the last 5 days."""
    h = Habit("Test", "daily")
    today = datetime.now()
    h.add_completion((today - timedelta(days=0)).isoformat())
    h.add_completion((today - timedelta(days=1)).isoformat())
    h.add_completion((today - timedelta(days=2)).isoformat())
    h.add_completion((today - timedelta(days=3)).isoformat())
    h.add_completion((today - timedelta(days=4)).isoformat())
    assert h.get_streak() == 5

def test_broken_daily_streak():
    """Tests a daily streak that was broken before the current streak."""
    h = Habit("Test", "daily")
    today = datetime.now()
    h.add_completion((today - timedelta(days=0)).isoformat())
    h.add_completion((today - timedelta(days=1)).isoformat())
    h.add_completion((today - timedelta(days=4)).isoformat())
    h.add_completion((today - timedelta(days=5)).isoformat())
    assert h.get_streak() == 2
    
def test_perfect_weekly_streak():
    """Tests a perfect weekly streak for the last 3 weeks."""
    h = Habit("Test", "weekly")
    today = datetime.now()
    h.add_completion((today - timedelta(weeks=0)).isoformat())
    h.add_completion((today - timedelta(weeks=1)).isoformat())
    h.add_completion((today - timedelta(weeks=2)).isoformat())
    assert h.get_streak() == 3

def test_streak_is_zero_if_not_current():
    """Tests that the streak is 0 if the last completion was too long ago."""
    h = Habit("Test", "daily")
    today = datetime.now()
    h.add_completion((today - timedelta(days=2)).isoformat())
    h.add_completion((today - timedelta(days=3)).isoformat())
    assert h.get_streak() == 0