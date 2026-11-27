PEAK_SURCHARGE = 0.25
WEEKEND_DISCOUNT = 0.25
MEMBER_DISCOUNT = 0.20
LOST_TICKET_FEE = 25.00

def ask_yes_no(prompt: str) -> bool:
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("Please enter 'yes' or 'no'.")

def ask_entry_hour() -> int:
    while True:
        try:
            hour = int(input("Time entered (24-hour format): "))
            if 0 <= hour < 24:
                return hour
            print("Invalid time. Please enter a valid hour (0-23).")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def calculate_fee(vehicle_type, minutes, is_member, entry_hour, is_weekend, lost_ticket):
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

def print_receipt(vehicle_type, minutes, is_member, is_peak, is_weekend, lost_ticket, total_fee):
    print("\n--- Parking Receipt ---")
    print(f"Vehicle Type     : {vehicle_type.capitalize()}")
    print(f"Parking Duration : {minutes} minutes")
    print(f"Billed Hours     : {calculate_billed_hours(minutes)} hours")
    print(f"Peak Hour        : {'Yes' if is_peak else 'No'}")
    print(f"Weekend Rate     : {'Yes' if is_weekend else 'No'}")
    print(f"Lost Ticket      : {'Yes' if lost_ticket else 'No'}")
    print(f"Membership       : {'Member (20% off)' if is_member else 'Non-member'}")
    print(f"Total Fee        : ${total_fee:.2f}")
    print("-----------------------\n")

def main():
    total_vehicles = 0
    total_revenue = 0.0
    member_revenue = 0.0
    non_member_revenue = 0.0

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