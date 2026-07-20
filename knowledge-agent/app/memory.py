import sqlite3

DATABASE = "user_memory.db"


def create_database():
    """
    Create the SQLite database and memory table.
    """
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT NOT NULL,
            preference_key TEXT NOT NULL,
            preference_value TEXT NOT NULL,
            UNIQUE(user_id, preference_key)
        )
    """)

    connection.commit()
    connection.close()
    print("User memory database ready.")


def save_preference(user_id, key, value):
    """
    Save or update a user preference.
    """
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO user_memory
        (user_id, preference_key, preference_value)
        VALUES (?, ?, ?)
        ON CONFLICT(user_id, preference_key)
        DO UPDATE SET preference_value = excluded.preference_value
    """, (user_id, key, value))

    connection.commit()
    connection.close()

    print(f"Saved: {key} = {value}")


def get_preferences(user_id):
    """
    Return all preferences for a user.
    """
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT preference_key, preference_value
        FROM user_memory
        WHERE user_id = ?
    """, (user_id,))

    rows = cursor.fetchall()
    connection.close()

    preferences = {}

    for key, value in rows:
        preferences[key] = value

    return preferences


def clear_preferences(user_id):
    """
    Remove all preferences for a user.
    """
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM user_memory
        WHERE user_id = ?
    """, (user_id,))

    connection.commit()
    connection.close()

    print(f"Memory cleared for {user_id}")


def list_preferences(user_id):
    """
    Print stored preferences.
    """
    preferences = get_preferences(user_id)

    if not preferences:
        print("No preferences found.")
        return

    print(f"\nPreferences for {user_id}\n")

    for key, value in preferences.items():
        print(f"{key} : {value}")


if __name__ == "__main__":
    create_database()

    # Example usage
    save_preference("1", "theme", "dark")
    save_preference("1", "language", "English")
    save_preference("1", "font_size", "16")

    list_preferences("1")

    # Update a preference
    save_preference("1", "theme", "light")

    print(get_preferences("1"))

    # Uncomment to clear all preferences
    # clear_preferences("1")