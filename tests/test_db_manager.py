import sqlite3
import pytest
import sys
import os

# This makes sure we can import from the 'src' directory
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.db_manager import get_db_connection, add_habit, get_habit_by_name
from src.habit import Habit

@pytest.fixture
def db_connection():
    """
    Creates a temporary, in-memory database for testing.
    (테스트를 위해 임시로 메모리에 데이터베이스를 만듭니다.)
    """
    # Use :memory: to create a DB in RAM instead of a file
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    
    # We still need to create the tables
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
    
    # Teardown: close the connection after the test is done
    conn.close()

def test_add_and_get_habit(db_connection):
    """
    Tests adding a habit and then retrieving it.
    (습관을 추가하고 다시 가져오는 기능을 테스트합니다.)
    """
    # Arrange: Add a new habit
    add_habit(db_connection, "Test workout", "daily")
    
    # Act: Retrieve the habit
    retrieved_habit = get_habit_by_name(db_connection, "Test workout")
    
    # Assert: Check if the retrieved data is correct
    assert retrieved_habit is not None
    assert retrieved_habit.name == "Test workout"
    assert retrieved_habit.periodicity == "daily"
    assert isinstance(retrieved_habit, Habit)