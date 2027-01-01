def main():
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]

    while True:
        try:
            date_input = input("Date: ").strip()


            if "/" in date_input:
                parts = date_input.split("/")
                if len(parts) == 3:
                    month, day, year = parts
                    month = int(month)
                    day = int(day)
                    year = int(year)

                    if 1 <= month <= 12 and 1 <= day <= 31:
                        print(f"{year:04}-{month:02}-{day:02}")
                        break

            
            elif "," in date_input:
                month_day, year = date_input.split(",")
                month_day = month_day.strip()
                year = int(year.strip())

                month_name, day = month_day.split(" ")
                month_name = month_name.capitalize()
                day = int(day)

                if month_name in months and 1 <= day <= 31:
                    month = months.index(month_name) + 1
                    print(f"{year:04}-{month:02}-{day:02}")
                    break

        except (ValueError, IndexError):
            continue

if __name__ == "__main__":
    main()
