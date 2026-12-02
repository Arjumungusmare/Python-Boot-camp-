vehicle_type = input("What is your vehicle type: ").lower()
fastag_input = input("What is your fastag_active: ").lower()
holiday_input = input("Is today Holiday: ").lower()

fastag_active = fastag_input == "yes"
is_national_holiday = holiday_input == "yes"

if fastag_active:
    if is_national_holiday:
        print("Festive waiver applied: half toll")

    elif vehicle_type == "car":
        print("Toll amount: 100 rupees")
    elif vehicle_type == "suv":
        print("Toll amount: 150 rupees")
    elif vehicle_type == "truck":
        print("Toll amount: 300 rupees")
    else:
        print("Invalid vehicle category")
else:
    print("Double toll penalty applied: cash mode")