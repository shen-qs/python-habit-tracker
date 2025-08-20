from src.db_manager import initialize_database, seed_database

if __name__ == "__main__":
    print("Setting up the database...")
    initialize_database()
    seed_database()
    print("Setup complete.")