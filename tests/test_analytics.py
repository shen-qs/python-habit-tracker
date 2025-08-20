import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.habit import Habit
from src.analytics import get_habits_by_periodicity, get_longest_streak_of_all

@pytest.fixture
def sample_habits():
    """
    Creates a sample list of Habit objects for testing analytics.
    """
    h1 = Habit("H1", "daily")
    h2 = Habit("H2", "daily")
    h3 = Habit("H3", "weekly")
    return [h1, h2, h3]

def test_get_habits_by_periodicity(sample_habits):
    """
    Tests filtering habits by their periodicity.
    """
    daily_habits = get_habits_by_periodicity(sample_habits, "daily")
    assert len(daily_habits) == 2
    assert daily_habits[0].name == "H1"
    assert daily_habits[1].name == "H2"

    weekly_habits = get_habits_by_periodicity(sample_habits, "weekly")
    assert len(weekly_habits) == 1
    assert weekly_habits[0].name == "H3"

def test_get_longest_streak_of_all(sample_habits):
    """
    Tests finding the longest streak from a list of habits.
    """
    # Arrange: Add some completions to create streaks
    sample_habits[0].add_completion("2025-08-20T10:00:00") # Streak = 1
    
    sample_habits[1].add_completion("2025-08-20T10:00:00") # Streak = 3
    sample_habits[1].add_completion("2025-08-19T10:00:00")
    sample_habits[1].add_completion("2025-08-18T10:00:00")

    # Act: Find the longest streak
    longest_streak = get_longest_streak_of_all(sample_habits)
    
    # Assert: The longest streak should be 3
    assert longest_streak == 3