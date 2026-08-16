from datetime import datetime


def get_integer(prompt):
    while True:
        value = input(prompt).strip()

        try:
            return int(value)
        except ValueError:
            print("Please enter a valid number.")


def get_float(prompt):
    while True:
        value = input(prompt).strip()

        try:
            return float(value)
        except ValueError:
            print("Please enter a valid number.")


def get_required_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty.")


def get_date(prompt):
    while True:
        value = input(prompt).strip()

        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date.")
            print("Use format: YYYY-MM-DD")


def get_time(prompt):
    while True:
        value = input(prompt).strip()

        try:
            datetime.strptime(value, "%H:%M:%S")
            return value
        except ValueError:
            print("Invalid time.")
            print("Use format: HH:MM:SS")


def get_choice(prompt, choices):
    while True:
        value = input(prompt).strip()

        if value in choices:
            return value

        print("Invalid choice.")
        print("Available choices:", ", ".join(choices))