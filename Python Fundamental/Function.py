def Library_Fine_Policy_Update(late_day, book_type="standard", is_premium=False):
    book_type = book_type.lower()

    if late_day < 0:
        raise ValueError("Late days cannot be negative")

    if book_type not in ["standard", "reference"]:
        raise ValueError("Invalid book type")
    
    if book_type == "reference":
            total_fine = late_day * 20
    else:
        if late_day <= 5:
            total_fine = late_day * 5
        else:
            five_day = 5 * 5
            left_day = (late_day - 5) * 10
            total_fine = five_day + left_day

    if is_premium:
        dis = (total_fine * 20) / 100
        total_fine -= dis
        return total_fine
    else:
         return total_fine


print(Library_Fine_Policy_Update(-1))