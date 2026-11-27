"""
Parking Garage Billing System
"""

import math

# ---------- Constants ----------
HOURLY_RATES = {"motorcycle": 5.00, "car": 10.00, "truck": 15.00}
GRACE_MINUTES = 15
MAX_BILLED_HOURS = 8
MAX_MINUTES = 2880          # 2 days
PEAK_SURCHARGE = 0.25
WEEKEND_DISCOUNT = 0.25
MEMBER_DISCOUNT = 0.20
LOST_TICKET_FEE = 25.00


# ---------- Calculation functions (no input/print) ----------
def get_hourly_rate(vehicle_type: str) -> float:
    """Return the hourly rate for a vehicle type."""
    return HOURLY_RATES.get(vehicle_type, 0.00)


def calculate_billed_hours(minutes: int) -> int:
    """Free within the grace period, otherwise round up to whole hours (capped)."""
    if minutes <= GRACE_MINUTES:
        return 0
    return min(math.ceil(minutes / 60), MAX_BILLED_HOURS)


def is_peak_hour(hour: int) -> bool:
    """True if the entry hour is 7-9 AM or 5-7 PM."""
    return 7 <= hour < 9 or 17 <= hour < 19


def calculate_fee(vehicle_type: str, minutes: int, is_member: bool, entry_hour: int, is_weekend: bool, lost_ticket: bool) -> float:
    """Return the final fee after surcharge, discounts, and lost ticket fee."""
    fee = get_hourly_rate(vehicle_type) * calculate_billed_hours(minutes)
    if is_peak_hour(entry_hour):
        fee *= 1 + PEAK_SURCHARGE
    if is_weekend:
        fee *= 1 - WEEKEND_DISCOUNT
    if is_member:
        fee *= 1 - MEMBER_DISCOUNT
    if lost_ticket:
        fee += LOST_TICKET_FEE
    return fee


# ---------- Input functions ----------
def ask_vehicle_type() -> str:
    """Ask until a valid vehicle type is entered."""
    while True:
        vehicle_type = input("Enter vehicle type (motorcycle, car, truck): ").strip().lower()
        if vehicle_type in HOURLY_RATES:
            return vehicle_type
        print("Invalid vehicle type. Please try again.")


def ask_minutes() -> int:
    """Ask until a valid duration in minutes is entered."""
    while True:
        try:
            minutes = int(input("Enter parking duration in minutes: "))
            if 0 <= minutes < MAX_MINUTES:
                return minutes
            print("Duration must be between 0 and 2879 minutes. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def ask_entry_hour() -> int:
    """Ask until a valid entry hour (0-23) is entered."""
    while True:
        try:
            hour = int(input("Time entered (24-hour format): "))
            if 0 <= hour < 24:
                return hour
            print("Invalid time. Please enter a valid hour (0-23).")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def ask_yes_no(prompt: str) -> bool:
    """Ask a yes/no question and return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Please enter 'yes' or 'no'.")


# ---------- Output functions ----------
def print_receipt(vehicle_type, minutes, is_member, is_peak, is_weekend, lost_ticket, total_fee) -> None:
    """Print a receipt for one customer."""
    print("\n--- Parking Receipt ---")
    print(f"Vehicle Type     : {vehicle_type.capitalize()}")
    print(f"Parking Duration : {minutes} minutes")
    print(f"Billed Hours     : {calculate_billed_hours(minutes)} hours")
    print(f"Peak Hour        : {'Yes' if is_peak else 'No'}")
    print(f"Weekend Rate     : {'Yes' if is_weekend else 'No'}")
    print(f"Lost Ticket      : {'Yes' if lost_ticket else 'No'}")
    print(f"Membership       : {'Member (20% off)' if is_member else 'Non-member'}")
    print(f"Total Fee        : ${total_fee:,.2f}")
    print("-----------------------\n")


def print_summary(total_vehicles, total_revenue, member_revenue, non_member_revenue) -> None:
    """Print the end-of-day summary."""
    print("\n--- End-of-Day Summary ---")
    print(f"Customers served   : {total_vehicles}")
    print(f"Member revenue     : ${member_revenue:,.2f}")
    print(f"Non-member revenue : ${non_member_revenue:,.2f}")
    print(f"Total revenue      : ${total_revenue:,.2f}")
    print("--------------------------\n")


# ---------- Tests ----------
def run_tests() -> None:
    """Quick checks for the calculation functions."""
    assert calculate_billed_hours(15) == 0
    assert calculate_billed_hours(16) == 1
    assert calculate_billed_hours(70) == 2
    assert calculate_billed_hours(1000) == MAX_BILLED_HOURS
    assert is_peak_hour(8) is True
    assert is_peak_hour(12) is False
    assert calculate_fee("car", 60, False, 12, False, False) == 10.00
    assert calculate_fee("car", 60, True, 12, False, False) == 8.00
    assert calculate_fee("car", 60, False, 8, False, False) == 12.50
    assert calculate_fee("car", 60, False, 12, False, True) == 35.00


# ---------- Main ----------
def main() -> None:
    total_vehicles = 0
    total_revenue = 0.0
    member_revenue = 0.0
    non_member_revenue = 0.0

    print("Welcome to the Parking Garage Billing System!\n")

    while True:
        vehicle_type = ask_vehicle_type()
        minutes = ask_minutes()
        is_member = ask_yes_no("Are you a member? (yes/no): ")
        entry_hour = ask_entry_hour()
        is_weekend = ask_yes_no("Is it a weekend? (yes/no): ")
        lost_ticket = ask_yes_no("Did the customer lose their ticket? (yes/no): ")

        total_fee = calculate_fee(vehicle_type, minutes, is_member, entry_hour, is_weekend, lost_ticket)
        print_receipt(vehicle_type, minutes, is_member, is_peak_hour(entry_hour), is_weekend, lost_ticket, total_fee)

        total_vehicles += 1
        total_revenue += total_fee
        if is_member:
            member_revenue += total_fee
        else:
            non_member_revenue += total_fee

        if not ask_yes_no("Another customer? (yes/no): "):
            break

    print_summary(total_vehicles, total_revenue, member_revenue, non_member_revenue)


if __name__ == "__main__":
    run_tests()
    main()