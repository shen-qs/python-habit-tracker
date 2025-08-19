````markdown
# Habit Tracking CLI

A simple but powerful command-line application built with Python to help you define, track, and analyze your personal habits. This project was created as part of the "Object Oriented and Functional Programming with Python" course (DLBDSOOFPP01).

## Features

-   **Create Habits**: Easily define new daily or weekly habits.
-   **Complete Habits**: Check-off habits with a simple `done` command to log your progress.
-   **Delete Habits**: Remove habits you no longer wish to track.
-   **Analyze Progress**: Get a clear overview of all your habits, filter them by periodicity, and find your longest streak.
-   **Persistent Storage**: All data is reliably stored in a local SQLite database.
-   **Tested**: Core logic is verified with a suite of unit tests using `pytest`.

## Requirements

-   Python 3.7+

## Installation

1.  **Clone the repository:**
    (Note: This step will be done after we create the GitHub repo)
    ```bash
    git clone <your-repository-url>
    cd habit_tracker
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**
    -   On Windows:
        ```bash
        .\venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source venv/bin/activate
        ```

4.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

All commands are run from the project's root directory.

#### **Create a New Habit**
You will be prompted to enter the name and periodicity.
```bash
python -m src.cli create
```

#### **Complete a Habit**

Mark a habit as completed for the current period using the `done` shortcut.

```bash
python -m src.cli done "Your Habit Name"
```
D
*Example:* `python -m src.cli done "Read for 15 minutes"`

#### **Delete a Habit**

Permanently delete a habit and all its completion data.

```bash
python -m src.cli delete "Your Habit Name"
```

*Example:* `python -m src.cli delete "Go for a run"`

#### **Analyze Habits**

  - **List all habits:**
    ```bash
    python -m src.cli analyze
    ```
  - **List only daily habits:**
    ```bash
    python -m src.cli analyze -p daily
    ```
  - **Find the longest streak of all habits:**
    ```bash
    python -m src.cli analyze -l
    ```

## Running Tests

To ensure all core components are working correctly, you can run the suite of unit tests.

```bash
pytest
```