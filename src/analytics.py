from .habit import Habit

def get_habits_by_periodicity(habits: list[Habit], periodicity: str) -> list[Habit]: 
    """
    Filters a list of habits to return only those with a specific periodicity.
        """
    return [h for h in habits if h.periodicity == periodicity]

def get_longest_streak_of_all(habits: list[Habit]) -> int:
    """
    Finds the longest streak among a list of all habits.
    """
    if not habits:
        return 0
    
    return max(h.get_streak() for h in habits)