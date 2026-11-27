"""
Parking Garage Billing System
"""

import math

def lost_ticket_fee() -> float:
    return 25.00 #$25.00 represents the lost ticket fee

def weekend_rate() -> float:
    return 0.75 #0.75 represents a 25% discount for weekend rates

def ask_peak_hour(entry_hour: int) -> int:
    while True:
        try:
            entry_hour = int(input("Time entered (24-hour format): "))
            if 0 <= entry_hour < 24:
                return entry_hour
            else:
                print("Invalid time. Please enter a valid hour (0-23).")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def get_hourly_rate(vehicle_type):
    rates = {
        "motorcycle": 5.00,
        "car": 10.00,
        "truck": 15.00
    }
    return rates.get(vehicle_type, 0.00)

def calculate_billed_hours(minutes):
    MAX_BILLED_HOURS = 8
    
    if minutes <= 15:
        return 0  # Free for the first 15 minutes
    else:
        hours = math.ceil(minutes / 60)
        return min(hours, MAX_BILLED_HOURS)

def calculate_fee(vehicle_type, minutes, is_member):
    membership_discount = 0.80
    hourly_rate = get_hourly_rate(vehicle_type)
    billed_hours = calculate_billed_hours(minutes)
    total_fee = hourly_rate * billed_hours
    
    if is_peak_hour(ask_peak_hour(entry_hour = 0)):
        total_fee = total_fee * (1 + 0.25)  # Apply 25% surcharge for peak hours

    if is_member:
        total_fee *= membership_discount  # Apply 20% discount for members
    return total_fee

def ask_vehicle_type():
    while True:
        vehicle_type = input("Enter vehicle type (motorcycle, car, truck): ").strip().lower()
        if vehicle_type in ["motorcycle", "car", "truck"]:
            return vehicle_type
        else:
            print("Invalid vehicle type. Please try again.")

def is_peak_hour(hour: int) -> bool:
    return 7 <= hour < 9 or 17 <= hour < 19

def ask_minutes():
    while True:
        try:
            minutes = int(input("Enter parking duration in minutes: "))
            if 0 <= minutes < 2880:
                return minutes
            else:
                print("Duration cannot be negative and more than 2 days. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def ask_if_member():
    while True:
        member_input = input('are you a member? (yes/no): ').strip().lower()
        if member_input in ['yes', 'no']:
            return member_input == 'yes'
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")

def print_receipt(vehicle_type, minutes, is_member, total_fee, weekend_rate, peak_hour_rate):
    print("\n--- Parking Receipt ---")
    print(f"Vehicle Type     : {vehicle_type.capitalize()}")
    print(f"Parking Duration : {minutes} minutes")
    print(f"Peak Hour Rate   : {'Yes' if is_peak_hour(peak_hour_rate) else 'No'}")
    print(f"Weekend Rate     : {'Yes' if weekend_rate == 0.75 else 'No'}")
    print(f"Billed Hours     : {calculate_billed_hours(minutes)} hours")
    print(f"Subtotal Fee     : ${get_hourly_rate(vehicle_type) * calculate_billed_hours(minutes):.2f}")
    print(f"Membership Status: {'Member(20% off)' if is_member else 'Non-member(Full price)'}")
    print(f"Total Fee        : ${total_fee:.2f}")
    print("-----------------------\n")

def print_summary(total_vehicles, total_revenue, member_revenue, non_member_revenue):
    print("\n--- Summary ---")
    print(f"Customers served: {total_vehicles}")
    print(f"Member revenue: {member_revenue}")
    print(f"Non-member revenue: {non_member_revenue}")
    print(f"Total Vehicles Processed: {total_vehicles}")
    print(f"Total Revenue Collected: ${total_revenue:.2f}")
    print("----------------\n")

def main():
    total_vehicles = 0
    total_revenue = 0.0
    customer_served = 0
    member_revenue = 0.0
    non_member_revenue = 0.0
    
    while True:
        vehicle_type = ask_vehicle_type()
        minutes = ask_minutes()
        is_member = ask_if_member()
        
        total_fee = calculate_fee(vehicle_type, minutes, is_member)
        if is_member:
            member_revenue += total_fee
        else:
            non_member_revenue += total_fee

        weekend_input = input("Is it a weekend? (yes/no): ").strip().lower()
        if weekend_input == "yes":
            total_fee *= weekend_rate()
        else:
            print("No weekend rate applied.")

        print_receipt(vehicle_type, minutes, is_member, total_fee)
        total_vehicles += 1
        customer_served += 1
        total_revenue += total_fee
    
        lost_ticket = input("Did the customer lose their ticket? (yes/no): ").strip().lower()
        if lost_ticket == "yes":
            total_fee += lost_ticket_fee()
            print(f"Lost Ticket Fee Applied: ${lost_ticket_fee():.2f}")
            print(f"New Total Fee: ${total_fee:.2f}")
            if is_member:
                member_revenue += lost_ticket_fee()
            else:
                non_member_revenue += lost_ticket_fee()
            total_revenue += lost_ticket_fee()
        
        another = input('Another Customer (yes/no): ').strip().lower()
        if another == "no":
            break
        
        print_summary(total_vehicles, total_revenue, member_revenue, non_member_revenue)

if __name__ == "__main__":
    main()