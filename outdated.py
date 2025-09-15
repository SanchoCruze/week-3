months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True:
    date = input("Date: ").strip()

    try:
        if "/" in date:
            month, day, year = date.split("/")
            month, day, year = int(month), int(day), int(year)
        elif "," in date:
            month_str, day, year = date.replace(",", "").split()
            month_str = month_str.capitalize()
            if month_str not in months:
                raise ValueError
            month = months.index(month_str) + 1
            day, year = int(day), int(year)
        else:
            raise ValueError
        if 1 <= month <= 12 and 1 <= day <= 31:
            print(f"{year:04}-{month:02}-{day:02}")
            break
        else:
            raise ValueError

    except (ValueError, IndexError):
        continue
