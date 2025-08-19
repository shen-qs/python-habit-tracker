from datetime import datetime, timedelta

class Habit:
    def __init__(self, name: str, periodicity: str, creation_date: str = None, habit_id: int = None):
        """
        Initializes a new Habit object.
        """
        self.habit_id = habit_id # From database, will be set when loading. 
        self.name = name
        self.periodicity = periodicity
        
        if creation_date is None:
            self.creation_date = datetime.now().isoformat()
        else:
            self.creation_date = creation_date
            
        self.completions = [] # This list will store completion dates. 

    def add_completion(self, completion_date: str):
        """
        Adds a completion timestamp to the habit's completion list.
        """
        self.completions.append(completion_date)

    def get_streak(self):
        """
        Calculates the current streak for the habit based on its completions.
        """
        # If there are no completions, streak is 0.
        if not self.completions:
            return 0

        # Convert all string dates to datetime objects for comparison.
        sorted_completions = sorted([datetime.fromisoformat(c) for c in self.completions], reverse=True)
        
        # Define the expected gap between completions based on periodicity.
        if self.periodicity == 'daily':
            period_delta = timedelta(days=1)
        elif self.periodicity == 'weekly':
            period_delta = timedelta(weeks=1)
        else:
            return 0 # Should not happen with valid data. 

        streak = 0
        # Check if the most recent completion is within the current period.
        if datetime.now() - sorted_completions[0] > period_delta:
            return 0 # Streak is broken. 
        
        # If there's at least one valid completion, the streak is 1.
        streak = 1
        
        # Loop through the rest of the completions to count the streak.
        for i in range(len(sorted_completions) - 1):
            # Calculate the difference between a completion and the one before it.
            diff = sorted_completions[i] - sorted_completions[i+1]
            
            # If the difference is exactly one period, continue the streak.
            if diff <= period_delta:
                streak += 1
            else:
                # If the gap is too large, the streak is broken.
                break
                
        return streak