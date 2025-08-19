import sqlite3
import os
from datetime import datetime
from .habit import Habit

DB_FILE = os.path.join(os.path.dirname(__file__), '..', 'data', 'habits.db')

def get_db_connection():
    """Establishes a connection to the database."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def add_habit(conn, name: str, periodicity: str):
    """Adds a new habit to the database."""
    creation_date = datetime.now().isoformat()
    sql = "INSERT INTO habits (name, periodicity, creation_date) VALUES (?, ?, ?)"
    cursor = conn.cursor()
    cursor.execute(sql, (name, periodicity, creation_date))
    conn.commit()

def delete_habit(conn, name: str) -> bool:
    """
    Deletes a habit and all its completions from the database.
    Returns True if a habit was deleted, False otherwise.
    """
    cursor = conn.cursor()
    # First, get the ID of the habit to delete.
    cursor.execute("SELECT id FROM habits WHERE name = ?", (name,))
    data = cursor.fetchone()
    
    if data:
        habit_id = data['id']
        
        # Delete all completions associated with this habit.
        cursor.execute("DELETE FROM completions WHERE habit_id = ?", (habit_id,))
        
        # Delete the habit itself.
        cursor.execute("DELETE FROM habits WHERE id = ?", (habit_id,))
        
        conn.commit()
        return True
    
    return False # No habit with that name was found. 


def record_completion(conn, habit_id: int, completion_date: str = None):
    """Records a completion for a given habit."""
    if completion_date is None:
        completion_date = datetime.now().isoformat()
    sql = "INSERT INTO completions (habit_id, completion_date) VALUES (?, ?)"
    cursor = conn.cursor()
    cursor.execute(sql, (habit_id, completion_date))
    conn.commit()

def get_habit_by_name(conn, name: str) -> Habit | None:
    """Fetches a single habit and all its completions from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM habits WHERE name = ?", (name,))
    habit_data = cursor.fetchone()

    if habit_data:
        habit = Habit(
            habit_id=habit_data['id'],
            name=habit_data['name'],
            periodicity=habit_data['periodicity'],
            creation_date=habit_data['creation_date']
        )
        
        cursor.execute("SELECT completion_date FROM completions WHERE habit_id = ?", (habit.habit_id,))
        completions = cursor.fetchall()
        
        for comp in completions:
            habit.add_completion(comp['completion_date'])
        return habit
    
    return None

def get_all_habits(conn) -> list[Habit]:
    """Fetches all habits and their completions from the database."""
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM habits")
    all_habits_data = cursor.fetchall()
    
    habits_list = [get_habit_by_name(conn, habit_data['name']) for habit_data in all_habits_data]
        
    return habits_list