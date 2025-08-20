import sqlite3
import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.db_manager import add_habit, get_habit_by_name, delete_habit
from src.habit import Habit

@pytest.fixture
def db_connection():
    """Creates a temporary, in-memory database for testing."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE habits (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL,
        periodicity TEXT NOT NULL,
        creation_date TEXT NOT NULL
    )""")
    cursor.execute("""
    CREATE TABLE completions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        habit_id INTEGER,
        completion_date TEXT NOT NULL,
        FOREIGN KEY (habit_id) REFERENCES habits (id)
    )""")
    conn.commit()
    
    yield conn
    
    conn.close()

def test_add_and_get_habit(db_connection):
    """Tests adding a habit and then retrieving it."""
    add_habit(db_connection, "Test workout", "daily")
    retrieved_habit = get_habit_by_name(db_connection, "Test workout")
    
    assert retrieved_habit is not None
    assert retrieved_habit.name == "Test workout"
    assert retrieved_habit.periodicity == "daily"
    assert isinstance(retrieved_habit, Habit)

def test_delete_habit(db_connection):
    """
    Tests that a habit and its completions are deleted correctly.
    """
   
    habit_name = "To be deleted"
    add_habit(db_connection, habit_name, "weekly")
  
    delete_habit(db_connection, habit_name)
    
    retrieved_habit = get_habit_by_name(db_connection, habit_name)
    assert retrieved_habit is None