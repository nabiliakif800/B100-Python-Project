"""Member model for the Azerbaijan Library Management System."""


class Member:
    """Represent a registered member of the Azerbaijan library."""

    def __init__(self, member_id, name, email):
        self.member_id = str(member_id).strip()
        self.name = name.strip()
        self.email = email.strip()

    def update_contact(self, name=None, email=None):
        """Update the member's name and/or email address."""
        if name is not None and name.strip():
            self.name = name.strip()
        if email is not None:
            self.change_email(email)

    def change_email(self, email):
        """Change the member's email address after basic validation."""
        email = email.strip()
        if "@" not in email or "." not in email.split("@")[-1]:
            raise ValueError("Please enter a valid email address.")
        self.email = email

    def display_details(self):
        """Return a readable member summary."""
        return f"{self.member_id}: {self.name} ({self.email})"

    def to_dict(self):
        """Convert the member to a CSV-friendly dictionary."""
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
        }
