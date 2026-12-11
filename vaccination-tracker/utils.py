"""Input, validation, and terminal display helpers."""

from datetime import datetime


def print_banner():
    """Display a welcome banner."""
    print("=" * 60)
    print("       VACCINATION TRACKER")
    print("=" * 60)
    print("Welcome! Record and review vaccination information.\n")


def print_section(title):
    """Display a clear section heading."""
    print("\n" + "-" * 60)
    print(title)
    print("-" * 60)


def print_success(message):
    """Display a successful result."""
    print(f"SUCCESS: {message}")


def print_error(message):
    """Display a friendly error message."""
    print(f"ERROR: {message}")


def get_menu_choice(prompt):
    """Read an integer; never let invalid input stop the program."""
    while True:
        try:
            text = input(f"{prompt}: ").strip()
            if text == "":
                print_error("Please enter a number.")
                continue
            return int(text)
        except ValueError:
            print_error("Please enter a whole number.")
        except (EOFError, KeyboardInterrupt):
            print("\nReturning to the menu safely.")
            return -1


def get_positive_number(prompt, allow_zero=False):
    """Read a whole number, with an option to allow zero."""
    while True:
        number = get_menu_choice(prompt)
        if number < 0:
            print_error("Please enter a valid number.")
        elif number == 0 and not allow_zero:
            print_error("The number must be greater than zero.")
        else:
            return number


def get_non_empty_text(prompt):
    """Read text and repeat until a non-empty answer is entered."""
    while True:
        try:
            text = input(f"{prompt}: ").strip()
            if text:
                return text
            print_error("This answer cannot be empty.")
        except (EOFError, KeyboardInterrupt):
            print("\nPlease enter the answer again.")


def get_date_tuple(prompt):
    """Ask for DD/MM/YYYY and return a (day, month, year) tuple."""
    while True:
        text = get_non_empty_text(f"{prompt} (DD/MM/YYYY)")
        parts = text.split("/")

        if len(parts) != 3:
            print_error("Use the format DD/MM/YYYY.")
            continue

        try:
            day = int(parts[0])
            month = int(parts[1])
            year = int(parts[2])
            date_tuple = (day, month, year)

            datetime(year, month, day)
            if datetime(year, month, day) > datetime.now():
                print_error("The date cannot be in the future.")
                continue
            return date_tuple
        except ValueError:
            print_error("Please enter a valid real date.")


def format_date(date_tuple):
    """Format a (day, month, year) tuple for terminal output."""
    day, month, year = date_tuple
    return f"{day:02d}/{month:02d}/{year}"
