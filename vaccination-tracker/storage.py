"""In-memory dictionaries and simple record helper functions."""


patients = {}
vaccines = {}
vaccination_records = {}


def add_record(collection, key, value):
    """Add an object to a dictionary using a unique key."""
    collection[key] = value
    return value


def display_records(collection, empty_message):
    """Display every object's display_info() result in a dictionary."""
    if not collection:
        print(empty_message)
        return

    for value in collection.values():
        print(value.display_info())
