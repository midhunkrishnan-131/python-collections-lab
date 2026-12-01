"""Dictionary-based contact book."""

contacts = {}


def add_contact(name, phone):
    """Add or replace a contact using the phone number as the key."""
    contacts[phone] = name


def find_contact(phone):
    """Return the contact name for a phone number, or None if missing."""
    return contacts.get(phone)


def delete_contact(phone):
    """Delete a contact and return its name, or None if missing."""
    return contacts.pop(phone, None)


def list_contacts():
    """Return all contacts as a list of phone-number/name pairs."""
    return list(contacts.items())


# Do not use a mutable default argument such as contacts={} in a function.
# Mutable defaults are created once and then shared between function calls,
# which can cause unexpected state to persist from one call to another.


if __name__ == "__main__":
    add_contact("Midhun", "99999")
    add_contact("Alex", "88888")

    print("Find 99999:", find_contact("99999"))
    print("Find missing:", find_contact("11111"))

    print("All contacts:", list_contacts())

    print("Deleted:", delete_contact("88888"))
    print("After delete:", list_contacts())
