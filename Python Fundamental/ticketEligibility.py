# building a ticket-booking system similar to IRCTC.
age = int(input("Enter passenger age: "))
gendar = input("Enter passenger gender (male/female): ").lower()
traveling_alone = input("Is passenger traveling alone? (yes/no): ").lower()
ticket_type = input("Enter ticket type (tatkal/non-tatkal): ").lower()
blackout_holiday = input("Is journey on a blackout holiday? (yes/no): ").lower()

Special_senior_citizen = age >= 60
Female_alone = gendar == "female" or traveling_alone == "yes" 

Booking_type = ticket_type == "non-tatkal"
new_blackout_holiday = blackout_holiday == "no"

if(Special_senior_citizen or Female_alone) and Booking_type and new_blackout_holiday:
    print("Passenger is eligible for lower-berth preference and ticket discount.")
else:
    print("Passenger is not eligible.")