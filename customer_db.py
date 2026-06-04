import os
import sqlite3

DB_FILENAME = "customer_data.sqlite3"


def initialize_database(db_path: str) -> sqlite3.Connection:
    """Create the SQLite database and required tables if they do not exist."""
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS booking_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_id TEXT UNIQUE NOT NULL,
            full_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            destination TEXT,
            number_of_travelers INTEGER DEFAULT 1,
            trip_duration INTEGER,
            start_date TEXT,
            end_date TEXT,
            guide_required TEXT,
            price_per_person INTEGER,
            total_amount INTEGER,
            booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    connection.commit()
    return connection


def add_booking_request(connection: sqlite3.Connection) -> None:
    """Add a new travel booking request with validation and safe parameterized SQL."""
    full_name = input("Enter full name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()
    destination = input("Enter destination: ").strip()
    trip_duration_input = input("Enter trip duration in days: ").strip()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()
    guide_required = input("Guide required? (yes/no): ").strip()

    if not full_name:
        print("Error: Full name cannot be empty.")
        return
    if not phone:
        print("Error: Phone number cannot be empty.")
        return
    if not email:
        print("Error: Email address cannot be empty.")
        return

    trip_duration = None
    if trip_duration_input:
        try:
            trip_duration = int(trip_duration_input)
        except ValueError:
            print("Warning: Trip duration must be an integer. Saving as NULL.")

    connection.execute(
        "INSERT INTO booking_requests (full_name, phone, email, destination, trip_duration, start_date, end_date, guide_required) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (full_name, phone, email, destination or None, trip_duration, start_date or None, end_date or None, guide_required or None),
    )
    connection.commit()
    print("Booking request saved successfully.")


def view_booking_requests(connection: sqlite3.Connection) -> None:
    """Display all travel booking requests from customers."""
    cursor = connection.cursor()
    cursor.execute(
        "SELECT id, full_name, phone, email, destination, trip_duration, start_date, end_date, guide_required FROM booking_requests ORDER BY id ASC"
    )
    rows = cursor.fetchall()

    if not rows:
        print("No booking requests found.")
        return

    print("\nBooking Requests:\n")
    for row in rows:
        print(f"ID: {row[0]}")
        print(f"Full Name: {row[1]}")
        print(f"Phone: {row[2]}")
        print(f"Email: {row[3]}")
        print(f"Destination: {row[4]}")
        print(f"Trip Duration: {row[5]}")
        print(f"Start Date: {row[6]}")
        print(f"End Date: {row[7]}")
        print(f"Guide Required: {row[8]}")
        print("-" * 40)


def prompt_menu_choice() -> str:
    """Display the main menu and return the selected option."""
    print("\nTravel Booking Requests Interface")
    print("1. Add Booking Request")
    print("2. View Booking Requests")
    print("3. Exit")
    return input("Choose an option (1-3): ").strip()


def main() -> None:
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_FILENAME)
    connection = initialize_database(db_path)

    try:
        while True:
            choice = prompt_menu_choice()
            if choice == "1":
                add_booking_request(connection)
            elif choice == "2":
                view_booking_requests(connection)
            elif choice == "3":
                print("Exiting and closing database connection.")
                break
            else:
                print("Invalid option. Please choose 1, 2, or 3.")
    except KeyboardInterrupt:
        print("\nInterrupted by user. Shutting down gracefully.")
    finally:
        connection.close()


if __name__ == "__main__":
    main()
