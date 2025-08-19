import click
from .db_manager import get_db_connection, add_habit, delete_habit, get_all_habits, get_habit_by_name, record_completion
from .analytics import get_habits_by_periodicity, get_longest_streak_of_all

@click.group()
def main():
    """A Command-Line Tool for Habit Tracking."""
    pass

@main.command()
@click.option('--name', prompt='Habit name', help='The name of the habit.')
@click.option('--periodicity', prompt='Periodicity (daily/weekly)', help='The periodicity of the habit.')
def create(name, periodicity):
    """Creates a new habit."""
    sane_periodicity = periodicity.strip().lower()

    if sane_periodicity not in ['daily', 'weekly']:
        click.echo("Error: Periodicity must be either 'daily' or 'weekly'.")
        return

    conn = get_db_connection()
    add_habit(conn, name, sane_periodicity)
    conn.close()
    click.echo(f"Habit '{name}' with {sane_periodicity} periodicity created successfully!")

@main.command()
@click.argument('name')
def complete(name):
    """Records a completion for a specific habit."""
    conn = get_db_connection()
    habit = get_habit_by_name(conn, name)

    if habit:
        record_completion(conn, habit.habit_id)
        click.echo(f"Successfully completed '{name}'! Keep it up!")
    else:
        click.echo(f"Error: Habit '{name}' not found.")

    conn.close()

@main.command()
@click.argument('name')
def delete(name):
    """Deletes a habit."""
    conn = get_db_connection()
    if delete_habit(conn, name):
        click.echo(f"Habit '{name}' was successfully deleted.")
    else:
        click.echo(f"Error: Habit '{name}' not found.")
    conn.close()

@main.command()
@click.option('--periodicity', '-p', type=click.Choice(['daily', 'weekly']), help="Filter habits by periodicity.")
@click.option('--longest', '-l', is_flag=True, help="Show the longest streak of all habits.")
def analyze(periodicity, longest):
    """Lists and analyzes habits."""
    conn = get_db_connection()
    all_habits = get_all_habits(conn)
    conn.close()

    if longest:
        longest_streak = get_longest_streak_of_all(all_habits)
        click.echo(f"The longest streak of all habits is: {longest_streak}")
        return

    if periodicity:
        habits_to_show = get_habits_by_periodicity(all_habits, periodicity)
    else:
        habits_to_show = all_habits

    if not habits_to_show:
        click.echo("No habits found that match your criteria.")
        return

    click.echo("------------------------------------")
    for habit in habits_to_show:
        streak = habit.get_streak()
        click.echo(f"- {habit.name} ({habit.periodicity}) | Current Streak: {streak}")
    click.echo("------------------------------------")

if __name__ == '__main__':
    main()